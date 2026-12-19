"""Shared COHV report builders for authorized portal scopes.

Each report follows the COHV reporting format: a "Volunteer and reporting
period" block (the volunteers authorized by the calling portal) is returned
alongside the module's own records for the chosen date range. The frontend
stamps the volunteer block on top of every module's PDF / Excel export.

Only the record types described in the COHV reporting format are exposed here:
event, referral, awareness, sample, training imparted, training attended,
success story, and the monthly summary.
"""

from datetime import date, datetime, time
from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session



def _fmt(value: Any) -> Any:
    """Render a DB value as a plain, export-friendly string."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M")
    if isinstance(value, date):
        return value.strftime("%Y-%m-%d")
    if isinstance(value, time):
        return value.strftime("%H:%M")
    return str(value)


# ---------------------------------------------------------------------------
# Volunteer and reporting period block (green-highlighted header, every report)
# ---------------------------------------------------------------------------

VOLUNTEER_COLUMNS = [
    "#", "Volunteer name", "COHV ID", "COHV type", "Designation",
    "Institution", "State", "District", "Block", "Gram Panchayat",
    "Village", "Mobile", "E-mail", "Supervisor",
]

# Per-volunteer "who did how much" breakdown (scoped to the reporting period).
ACTIVITY_COLUMNS = [
    "#", "Volunteer name", "COHV ID", "Events", "Referrals", "Awareness",
    "Samples", "Trainings imparted", "Trainings attended", "Success stories", "Total",
]

_ACTIVITY_TABLES = [
    ("event_report", "event_date"),
    ("referral", "referral_date"),
    ("awareness_activity", "activity_date"),
    ("sample_support", "sample_date"),
    ("training_imparted", "training_date"),
    ("training_attended", "training_date"),
    ("success_story", "story_date"),
]

# For a single-module report, the activity summary shows only that module's
# count per volunteer: report_type -> (table, date column, count-column label).
MODULE_ACTIVITY = {
    "event": ("event_report", "event_date", "Events"),
    "referral": ("referral", "referral_date", "Referrals"),
    "awareness": ("awareness_activity", "activity_date", "Awareness activities"),
    "sample": ("sample_support", "sample_date", "Samples"),
    "training_imparted": ("training_imparted", "training_date", "Trainings imparted"),
    "training_attended": ("training_attended", "training_date", "Trainings attended"),
    "success_story": ("success_story", "story_date", "Success stories"),
}


def _volunteer_activity_single(db: Session, ids: list[int], tbl: str, date_col: str,
                               from_date: str | None, to_date: str | None) -> list[list[str]]:
    """One row per volunteer with their count for a single module (period)."""
    if not ids:
        return []
    base = db.execute(
        text(
            "SELECT volunteer_id, volunteer_name, volunteer_code "
            "FROM public.volunteer_registration "
            "WHERE volunteer_id = ANY(:ids) ORDER BY volunteer_name, volunteer_id"
        ),
        {"ids": ids},
    ).mappings().all()

    params: dict[str, Any] = {"ids": ids}
    filt = ""
    if from_date:
        filt += f" AND {date_col} >= :from_date"; params["from_date"] = from_date
    if to_date:
        filt += f" AND {date_col} <= :to_date"; params["to_date"] = to_date
    counts: dict[int, int] = {}
    for vid, n in db.execute(
        text(f"SELECT volunteer_id, count(*) AS n FROM public.{tbl} "
             f"WHERE volunteer_id = ANY(:ids){filt} GROUP BY volunteer_id"),
        params,
    ):
        counts[vid] = n

    return [
        [str(i), _fmt(r["volunteer_name"]), _fmt(r["volunteer_code"]),
         str(counts.get(r["volunteer_id"], 0))]
        for i, r in enumerate(base, start=1)
    ]


def _volunteer_activity(db: Session, ids: list[int],
                        from_date: str | None, to_date: str | None) -> list[list[str]]:
    """One row per volunteer with their record counts for the period."""
    if not ids:
        return []

    # base list in the same name order used by the details block
    base = db.execute(
        text(
            "SELECT volunteer_id, volunteer_name, volunteer_code "
            "FROM public.volunteer_registration "
            "WHERE volunteer_id = ANY(:ids) ORDER BY volunteer_name, volunteer_id"
        ),
        {"ids": ids},
    ).mappings().all()

    counts: dict[int, dict[str, int]] = {r["volunteer_id"]: {} for r in base}
    for tbl, date_col in _ACTIVITY_TABLES:
        params: dict[str, Any] = {"ids": ids}
        filt = ""
        if from_date:
            filt += f" AND {date_col} >= :from_date"; params["from_date"] = from_date
        if to_date:
            filt += f" AND {date_col} <= :to_date"; params["to_date"] = to_date
        q = (f"SELECT volunteer_id, count(*) AS n FROM public.{tbl} "
             f"WHERE volunteer_id = ANY(:ids){filt} GROUP BY volunteer_id")
        for vid, n in db.execute(text(q), params):
            if vid in counts:
                counts[vid][tbl] = n

    out = []
    for i, r in enumerate(base, start=1):
        c = counts[r["volunteer_id"]]
        vals = [c.get(tbl, 0) for tbl, _ in _ACTIVITY_TABLES]
        out.append([
            str(i), _fmt(r["volunteer_name"]), _fmt(r["volunteer_code"]),
            *[str(v) for v in vals], str(sum(vals)),
        ])
    return out


def _volunteer_details(db: Session, ids: list[int], *, district_scope: tuple[int, int | None] | None = None) -> list[list[str]]:
    if not ids:
        return []
    supervisor_scope = ""
    parameters: dict[str, Any] = {"ids": ids}
    if district_scope is not None:
        supervisor_scope = " AND sup.state_lgd_code = :scope_state"
        if district_scope[1] is not None:
            supervisor_scope += " AND sup.district_lgd_code = :scope_district"
            parameters["scope_district"] = district_scope[1]
        parameters["scope_state"] = district_scope[0]
    rows = db.execute(
        text(
            f"""
            SELECT v.volunteer_name,
                   v.volunteer_code,
                   COALESCE(dm.department_name, v.department_name) AS cohv_type,
                   pr.profession_name AS designation,
                   COALESCE(inst.option_name, NULLIF(v.institution_name, ''), v.other_institution_name) AS institution,
                   h.state_name, h.district_name, h.block_name,
                   h.gram_panchayat_name, h.village_name,
                   v.mobile_no, v.email,
                   sup.supervisor_name AS supervisor
            FROM public.volunteer_registration v
            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
            LEFT JOIN public.profession_master pr ON pr.profession_id = v.profession_id
            LEFT JOIN public.cohv_institution_type_master inst ON inst.institution_type_id = v.institution_type_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
            LEFT JOIN public.cohv_supervisor sup ON sup.supervisor_id = v.supervisor_id{supervisor_scope}
            WHERE v.volunteer_id = ANY(:ids)
            ORDER BY v.volunteer_name, v.volunteer_id
            """
        ),
        parameters,
    ).mappings().all()

    out = []
    for i, r in enumerate(rows, start=1):
        out.append([
            str(i),
            _fmt(r["volunteer_name"]), _fmt(r["volunteer_code"]), _fmt(r["cohv_type"]),
            _fmt(r["designation"]), _fmt(r["institution"]), _fmt(r["state_name"]),
            _fmt(r["district_name"]), _fmt(r["block_name"]), _fmt(r["gram_panchayat_name"]),
            _fmt(r["village_name"]), _fmt(r["mobile_no"]), _fmt(r["email"]),
            _fmt(r["supervisor"]),
        ])
    return out


# ---------------------------------------------------------------------------
# Module record definitions. Each: title, prefix, date column, columns, SQL.
# SQL selects the aliases named in `keys`; {date_filter} is substituted at run.
# ---------------------------------------------------------------------------

_DEFS: dict[str, dict[str, Any]] = {
    "event": {
        "title": "Event Report",
        "prefix": "VISIT",
        "date_col": "e.event_date",
        "columns": ["Record ID", "Volunteer", "Event", "Sector", "Date", "Time",
                    "Village", "Out-of-area", "Purpose of visit", "Area type",
                    "Total visits", "Population", "Observations", "Alert", "Status"],
        "keys": ["record_id", "volunteer", "event", "sector", "event_date", "event_time",
                 "village", "out_of_area", "purpose", "area_type", "total_visits",
                 "population", "observations", "alert", "status"],
        "sql": """
            SELECT e.event_report_code AS record_id, v.volunteer_name AS volunteer,
                   COALESCE(et.event_type_name, e.event_type_other) AS event,
                   e.sector_code AS sector, e.event_date, e.event_time,
                   h.village_name AS village, e.is_out_of_area AS out_of_area,
                   e.purpose_of_visit AS purpose, e.location_type AS area_type,
                   e.total_visits,
                   COALESCE(pt.population_type_name, e.population_other) AS population,
                   e.observations, e.alert_generated AS alert,
                   e.verification_status AS status
            FROM public.event_report e
            JOIN public.volunteer_registration v ON v.volunteer_id = e.volunteer_id
            LEFT JOIN public.event_type_master et ON et.event_type_id = e.event_type_id
            LEFT JOIN public.population_type_master pt ON pt.population_type_id = e.population_type_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = e.village_lgd_code
            WHERE e.volunteer_id = ANY(:ids){date_filter}
            ORDER BY e.event_date DESC, e.event_report_id DESC
        """,
    },
    "referral": {
        "title": "Referral",
        "prefix": "REF",
        "date_col": "r.referral_date",
        "columns": ["Record ID", "Volunteer", "Stream", "Facility", "Village",
                    "Linked event", "Event date", "Referral date", "Reason",
                    "Follow-up status", "Follow-up date", "Status"],
        "keys": ["record_id", "volunteer", "stream", "facility", "village",
                 "linked_event", "event_date", "referral_date", "reason",
                 "follow_up_status", "follow_up_date", "status"],
        "sql": """
            SELECT r.referral_code AS record_id, v.volunteer_name AS volunteer,
                   r.referral_stream AS stream, f.referral_facility_name AS facility,
                   h.village_name AS village, ev.event_report_code AS linked_event,
                   r.event_date, r.referral_date, r.reason,
                   CASE WHEN r.is_followed_up THEN 'Completed' ELSE 'Awaiting' END AS follow_up_status,
                   r.followed_up_at::date AS follow_up_date,
                   r.verification_status AS status
            FROM public.referral r
            JOIN public.volunteer_registration v ON v.volunteer_id = r.volunteer_id
            LEFT JOIN public.referral_facility_master f
                   ON f.referral_facility_id = r.referral_facility_id
                  AND f.referral_stream = r.referral_stream
            LEFT JOIN public.event_report ev
              ON ev.event_report_id = r.event_report_id AND ev.volunteer_id = ANY(:ids)
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = r.village_lgd_code
            WHERE r.volunteer_id = ANY(:ids){date_filter}
            ORDER BY r.referral_date DESC, r.referral_id DESC
        """,
    },
    "awareness": {
        "title": "Awareness Activity",
        "prefix": "AWR",
        "date_col": "a.activity_date",
        "columns": ["Record ID", "Volunteer", "Activity", "Date", "Village",
                    "People reached", "Topic", "Departments", "Description", "Status"],
        "keys": ["record_id", "volunteer", "activity", "activity_date", "village",
                 "people_reached", "topic", "departments", "description", "status"],
        "sql": """
            SELECT a.awareness_code AS record_id, v.volunteer_name AS volunteer,
                   am.awareness_activity_name AS activity, a.activity_date,
                   h.village_name AS village, a.people_reached,
                   NULLIF(CONCAT_WS(', ',
                       (SELECT string_agg(tm.awareness_topic_name, ', ')
                          FROM public.awareness_topic_master tm
                         WHERE tm.awareness_topic_id = ANY(a.awareness_topic_id)),
                       NULLIF(a.topic_other, '')), '') AS topic,
                   NULLIF(CONCAT_WS(', ',
                       (SELECT string_agg(dm.department_name, ', ')
                          FROM public.department_master dm
                         WHERE dm.department_id = ANY(a.department_id)),
                       NULLIF(a.department_other, '')), '') AS departments,
                   a.description, a.verification_status AS status
            FROM public.awareness_activity a
            JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.awareness_activity_master am ON am.awareness_activity_id = a.awareness_activity_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            WHERE a.volunteer_id = ANY(:ids){date_filter}
            ORDER BY a.activity_date DESC, a.awareness_id DESC
        """,
    },
    "sample": {
        "title": "Sample Support",
        "prefix": "SMP",
        "date_col": "s.sample_date",
        "columns": ["Record ID", "Volunteer", "Sample type", "Date", "Village",
                    "Number of samples", "Status"],
        "keys": ["record_id", "volunteer", "sample_type", "sample_date", "village",
                 "sample_count", "status"],
        "sql": """
            SELECT s.sample_code AS record_id, v.volunteer_name AS volunteer,
                   sm.sample_type_name AS sample_type, s.sample_date,
                   h.village_name AS village, s.sample_count,
                   s.verification_status AS status
            FROM public.sample_support s
            JOIN public.volunteer_registration v ON v.volunteer_id = s.volunteer_id
            LEFT JOIN public.sample_type_master sm ON sm.sample_type_id = s.sample_type_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = s.village_lgd_code
            WHERE s.volunteer_id = ANY(:ids){date_filter}
            ORDER BY s.sample_date DESC, s.sample_id DESC
        """,
    },
    "training_imparted": {
        "title": "Capacity Building - Training Imparted",
        "prefix": "TRI",
        "date_col": "t.training_date",
        "columns": ["Record ID", "Volunteer", "Training", "Date", "Organised by",
                    "Duration", "Remarks", "Status"],
        "keys": ["record_id", "volunteer", "training", "training_date", "organised_by",
                 "duration", "remarks", "status"],
        "sql": """
            SELECT t.training_imparted_code AS record_id, v.volunteer_name AS volunteer,
                   tm.training_name AS training, t.training_date, t.organised_by,
                   t.duration, t.remarks, t.verification_status AS status
            FROM public.training_imparted t
            JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
            LEFT JOIN public.training_master tm ON tm.training_id = t.training_id
            WHERE t.volunteer_id = ANY(:ids){date_filter}
            ORDER BY t.training_date DESC, t.training_imparted_id DESC
        """,
    },
    "training_attended": {
        "title": "Capacity Building - Training Attended",
        "prefix": "TRA",
        "date_col": "t.training_date",
        "columns": ["Record ID", "Volunteer", "Training", "Date", "Venue",
                    "Chaired by", "Key points", "Certificate", "Status"],
        "keys": ["record_id", "volunteer", "training", "training_date", "venue",
                 "chaired_by", "key_points", "certificate", "status"],
        "sql": """
            SELECT t.training_attended_code AS record_id, v.volunteer_name AS volunteer,
                   tm.training_name AS training, t.training_date, t.venue,
                   t.chaired_by, t.key_points, t.certificate_issued AS certificate,
                   t.verification_status AS status
            FROM public.training_attended t
            JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
            LEFT JOIN public.training_master tm ON tm.training_id = t.training_id
            WHERE t.volunteer_id = ANY(:ids){date_filter}
            ORDER BY t.training_date DESC, t.training_attended_id DESC
        """,
    },
    "success_story": {
        "title": "Success Story",
        "prefix": "STY",
        "date_col": "s.story_date",
        "columns": ["Record ID", "Volunteer", "One Health issue", "Title", "Date",
                    "Situation", "What the volunteer did", "Outcome",
                    "Lesson learned", "Innovation", "Status"],
        "keys": ["record_id", "volunteer", "issue", "title", "story_date",
                 "situation", "action_taken", "outcome", "lessons", "innovation", "status"],
        "sql": """
            SELECT s.story_code AS record_id, v.volunteer_name AS volunteer,
                   s.one_health_issue AS issue, s.title, s.story_date,
                   s.situation, s.action_taken, s.outcome,
                   s.lessons_learned AS lessons, s.is_innovation AS innovation,
                   s.verification_status AS status
            FROM public.success_story s
            JOIN public.volunteer_registration v ON v.volunteer_id = s.volunteer_id
            WHERE s.volunteer_id = ANY(:ids){date_filter}
            ORDER BY s.story_date DESC, s.story_id DESC
        """,
    },
}

# Report types that this endpoint can produce (as per the COHV reporting format).
REPORT_TYPES = list(_DEFS.keys()) + ["monthly_summary"]


def _run_module(db: Session, def_: dict[str, Any], ids: list[int],
                from_date: str | None, to_date: str | None) -> list[list[str]]:
    params: dict[str, Any] = {"ids": ids}
    date_filter = ""
    if from_date:
        date_filter += f" AND {def_['date_col']} >= :from_date"
        params["from_date"] = from_date
    if to_date:
        date_filter += f" AND {def_['date_col']} <= :to_date"
        params["to_date"] = to_date
    sql = def_["sql"].replace("{date_filter}", date_filter)
    rows = db.execute(text(sql), params).mappings().all()
    keys = def_["keys"]
    return [[_fmt(r[k]) for k in keys] for r in rows]


def _monthly_summary(db: Session, ids: list[int],
                     from_date: str | None, to_date: str | None) -> dict[str, Any]:
    """The eight dashboard indicators plus the supporting counts, for the range."""
    def scalar(tbl: str, date_col: str, expr: str = "count(*)", extra: str = "") -> int:
        params: dict[str, Any] = {"ids": ids}
        filt = ""
        if from_date:
            filt += f" AND {date_col} >= :from_date"; params["from_date"] = from_date
        if to_date:
            filt += f" AND {date_col} <= :to_date"; params["to_date"] = to_date
        q = (f"SELECT {expr} FROM public.{tbl} "
             f"WHERE volunteer_id = ANY(:ids){filt}{(' AND ' + extra) if extra else ''}")
        return db.execute(text(q), params).scalar() or 0

    if not ids:
        rows = [[c[0], "0", c[2]] for c in _SUMMARY_ROWS]
        return {"columns": ["Indicator", "Count", "Notes"], "rows": rows}

    total_visits = scalar("event_report", "event_date", "COALESCE(SUM(total_visits),0)")
    alerts = scalar("event_report", "event_date", extra="alert_generated = TRUE")
    referrals = scalar("referral", "referral_date")
    pending = scalar("referral", "referral_date", extra="NOT is_followed_up")
    awareness = scalar("awareness_activity", "activity_date")
    people = scalar("awareness_activity", "activity_date", "COALESCE(SUM(people_reached),0)")
    imparted = scalar("training_imparted", "training_date")
    attended = scalar("training_attended", "training_date")
    samples = scalar("sample_support", "sample_date")
    sample_count = scalar("sample_support", "sample_date", "COALESCE(SUM(sample_count),0)")
    stories = scalar("success_story", "story_date")
    innovations = scalar("success_story", "story_date", extra="is_innovation = TRUE")

    verified = 0
    returned = 0
    for tbl, dcol in (("event_report", "event_date"), ("referral", "referral_date"),
                      ("awareness_activity", "activity_date"), ("sample_support", "sample_date"),
                      ("training_imparted", "training_date"), ("training_attended", "training_date"),
                      ("success_story", "story_date")):
        verified += scalar(tbl, dcol, extra="verification_status = 'VERIFIED'")
        returned += scalar(tbl, dcol, extra="verification_status = 'RETURNED'")

    rows = [
        ["Total visits", str(total_visits), "Sum of the Total visits field (Event reports)"],
        ["Alerts generated", str(alerts), "Event reports with Raise as alert ticked"],
        ["Referrals", str(referrals), "Referral records made"],
        ["Pending follow-ups", str(pending), "Referrals still Awaiting"],
        ["Awareness activities", str(awareness), f"People reached: {people}"],
        ["Trainings imparted", str(imparted), "Training imparted records"],
        ["Trainings attended", str(attended), "Training attended records"],
        ["Data pending for synchronisation", "0", "Device queue; not tracked on server"],
        ["Samples supported", str(samples), f"Samples sent: {sample_count}"],
        ["Success stories", str(stories), f"Best practice: {innovations}"],
        ["Reports verified", str(verified), "Records with status Verified"],
        ["Reports returned", str(returned), "Records Returned for correction"],
    ]
    return {"columns": ["Indicator", "Count", "Notes"], "rows": rows}


_SUMMARY_ROWS = [
    ["Total visits", "", "Sum of the Total visits field (Event reports)"],
    ["Alerts generated", "", "Event reports with Raise as alert ticked"],
    ["Referrals", "", "Referral records made"],
    ["Pending follow-ups", "", "Referrals still Awaiting"],
    ["Awareness activities", "", "People reached"],
    ["Trainings imparted", "", "Training imparted records"],
    ["Trainings attended", "", "Training attended records"],
    ["Data pending for synchronisation", "", "Device queue; not tracked on server"],
    ["Samples supported", "", "Samples sent"],
    ["Success stories", "", "Best practice"],
    ["Reports verified", "", "Records with status Verified"],
    ["Reports returned", "", "Records Returned for correction"],
]




def build_scoped_report(db: Session, *, ids: list[int], supervisor: dict[str, Any], report_type: str,
                        from_date: str | None, to_date: str | None,
                        district_scope: tuple[int, int | None] | None = None) -> dict[str, Any]:
    """Reuse report formats with a volunteer set authorized by the calling portal."""
    # Activity summary: for a single module show only that module's count per
    # volunteer; for the monthly summary show every module's counts.
    if report_type in MODULE_ACTIVITY:
        tbl, date_col, label = MODULE_ACTIVITY[report_type]
        activity_columns = ["#", "Volunteer name", "COHV ID", label]
        activity_rows = _volunteer_activity_single(db, ids, tbl, date_col, from_date, to_date)
    else:
        activity_columns = ACTIVITY_COLUMNS
        activity_rows = _volunteer_activity(db, ids, from_date, to_date)

    base: dict[str, Any] = {
        "report_type": report_type,
        "period": {"from": from_date or "", "to": to_date or ""},
        "supervisor": supervisor,
        "volunteer_count": len(ids),
        "volunteer_columns": VOLUNTEER_COLUMNS,
        "volunteers": (_volunteer_details(db, ids, district_scope=district_scope)
                       if district_scope is not None else _volunteer_details(db, ids)),
        "activity_columns": activity_columns,
        "activity": activity_rows,
    }

    if report_type == "monthly_summary":
        summary = _monthly_summary(db, ids, from_date, to_date)
        base.update({
            "title": "Monthly Summary",
            "prefix": "SUM",
            "columns": summary["columns"],
            "rows": summary["rows"],
        })
        return base

    def_ = _DEFS[report_type]
    rows = _run_module(db, def_, ids, from_date, to_date) if ids else []
    base.update({
        "title": def_["title"],
        "prefix": def_["prefix"],
        "columns": def_["columns"],
        "rows": rows,
    })
    return base
