from datetime import date
from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

# Who may be a volunteer's Reporting Supervisor: an active supervisor of the
# same department/COHV type (or one covering all types, cohv_type NULL) in the
# same state and district. The value is compared exactly as stored in
# department_master and cohv_supervisor (for example, "Public Health
# Department"). The registration dropdown and the registration check both use
# this one condition, so the API can never accept a supervisor the dropdown
# would not have shown.
def list_for(
    db: Session,
    *,
    department_id: int | None = None,
    department_name: str | None = None,
    state_lgd_code: int,
    district_lgd_code: int,
) -> list[dict[str, Any]]:
    where_clauses = [
        "s.is_active",
        "s.state_lgd_code = :state_lgd_code",
        "s.district_lgd_code = :district_lgd_code",
    ]
    params: dict[str, Any] = {
        "state_lgd_code": state_lgd_code,
        "district_lgd_code": district_lgd_code,
    }

    if department_id is not None:
        where_clauses.append("s.department_id = :department_id")
        params["department_id"] = department_id
    elif department_name:
        where_clauses.append("TRIM(s.department_name) = TRIM(:department_name)")
        params["department_name"] = department_name

    where_sql = " AND ".join(where_clauses)
    rows = db.execute(
        text(
            f"""
            SELECT
                s.supervisor_id,
                s.supervisor_code,
                s.supervisor_name,
                s.designation,
                s.department_id,
                COALESCE(dm.department_name, s.department_name) AS department_name
            FROM public.cohv_supervisor s
            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
            WHERE {where_sql}
            ORDER BY s.supervisor_name, s.supervisor_id
            """
        ),
        params,
    ).mappings().all()
    return [dict(row) for row in rows]


def by_location(
    db: Session,
    *,
    state_lgd_code: int,
    district_lgd_code: int,
    block_lgd_code: int | None = None,
) -> list[dict[str, Any]]:
    """Supervisors in one block, for the web sign-in dropdown. Includes the
    designation, COHV type and e-mail the sign-in form shows."""
    rows = db.execute(
        text(
            """
            SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name,
                   s.designation, s.department_id,
                   COALESCE(dm.department_name, s.department_name) AS department_name,
                   s.email
            FROM public.cohv_supervisor s
            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
            WHERE s.is_active
              AND s.state_lgd_code = :state_lgd_code
              AND s.district_lgd_code = :district_lgd_code
            ORDER BY s.supervisor_name, s.supervisor_id
            """
        ),
        {
            "state_lgd_code": state_lgd_code,
            "district_lgd_code": district_lgd_code,
        },
    ).mappings().all()
    return [dict(r) for r in rows]


def find_by_email(db: Session, email: str) -> dict[str, Any] | None:
    """The supervisor account for a sign-in e-mail, with what login needs."""
    row = db.execute(
        text(
            """
            SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name, s.designation,
                   s.department_id,
                   COALESCE(dm.department_name, s.department_name) AS department_name,
                   s.email, s.password_hash, s.is_active,
                   s.role_id, rm.role_code,
                   s.state_lgd_code, st.state_name,
                   s.district_lgd_code, d.district_name,
                   s.block_lgd_code, b.block_name
            FROM public.cohv_supervisor s
            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
            LEFT JOIN public.state_master st ON st.state_lgd_code = s.state_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = s.district_lgd_code
            LEFT JOIN public.block_master b ON b.block_lgd_code = s.block_lgd_code
            WHERE LOWER(s.email) = LOWER(:email)
            """
        ),
        {"email": email},
    ).mappings().one_or_none()
    return dict(row) if row else None


def find_by_id(db: Session, supervisor_id: int) -> dict[str, Any] | None:
    """The supervisor profile for a supervisor ID with state, district, block names."""
    row = db.execute(
        text(
            """
            SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name, s.designation,
                   s.department_id,
                   COALESCE(dm.department_name, s.department_name) AS department_name,
                   s.email, s.is_active,
                   s.role_id, rm.role_code,
                   s.state_lgd_code, st.state_name,
                   s.district_lgd_code, d.district_name,
                   s.block_lgd_code, b.block_name
            FROM public.cohv_supervisor s
            LEFT JOIN public.role_master rm ON rm.role_id = s.role_id
            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
            LEFT JOIN public.state_master st ON st.state_lgd_code = s.state_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = s.district_lgd_code
            LEFT JOIN public.block_master b ON b.block_lgd_code = s.block_lgd_code
            WHERE s.supervisor_id = :supervisor_id
            """
        ),
        {"supervisor_id": supervisor_id},
    ).mappings().one_or_none()
    return dict(row) if row else None


# Field-record tables that carry a verification_status, for the dashboard
# "awaiting verification" and performance counts.
_PENDING = ("SUBMITTED", "UNDER_REVIEW")
_RECORD_DATES = {
    "event_report": "event_date",
    "alert": "alert_date",
    "referral": "referral_date",
    "sample_support": "sample_date",
    "awareness_activity": "activity_date",
    "training_imparted": "training_date",
    "training_attended": "training_date",
    "meeting_attended": "meeting_date",
    "success_story": "story_date",
    "area_coverage": "period_from",
}


def team_summary(
    db: Session, supervisor_id: int, *, from_date: date | None = None, to_date: date | None = None
) -> dict[str, Any]:
    """Counts for the supervisor's dashboard, scoped to volunteers who report
    to this supervisor."""
    status_rows = db.execute(
        text(
            """
            SELECT status, array_agg(volunteer_id) AS volunteer_ids
            FROM public.volunteer_registration
            WHERE supervisor_id = :me
            GROUP BY status
            """
        ),
        {"me": supervisor_id},
    ).mappings().all()
    by_status = {r["status"]: len(r["volunteer_ids"]) for r in status_rows}
    team_ids = [volunteer_id for row in status_rows for volunteer_id in row["volunteer_ids"]]

    counts = {
        "awaiting_verification": 0, "total_visits": 0, "alerts_generated": 0,
        "open_alerts": 0, "referrals": 0, "referrals_followup": 0,
        "samples": 0, "awareness": 0, "trainings_imparted": 0,
        "trainings_attended": 0, "meetings": 0, "success_stories": 0,
    }

    if team_ids:
        params = {"ids": team_ids, "pending": list(_PENDING), "from_date": from_date, "to_date": to_date}

        def count_records(table: str, condition: str = "") -> int:
            query = f"SELECT count(*) FROM public.{table} WHERE volunteer_id = ANY(:ids)"
            if from_date is not None:
                query += f" AND {_RECORD_DATES[table]} >= :from_date"
            if to_date is not None:
                query += f" AND {_RECORD_DATES[table]} <= :to_date"
            return db.execute(text(query + condition), params).scalar_one()

        counts.update(
            awaiting_verification=sum(
                count_records(table, " AND verification_status = ANY(:pending)") for table in TABLE_PK_MAP
            ),
            total_visits=count_records("event_report"),
            alerts_generated=count_records("alert"),
            open_alerts=count_records("alert", " AND closure_status = 'OPEN'"),
            referrals=count_records("referral"),
            referrals_followup=count_records("referral", " AND NOT is_followed_up"),
            samples=count_records("sample_support"),
            awareness=count_records("awareness_activity"),
            trainings_imparted=count_records("training_imparted"),
            trainings_attended=count_records("training_attended"),
            meetings=count_records("meeting_attended"),
            success_stories=count_records("success_story"),
        )

    return {
        "team_total": len(team_ids),
        "pending_approvals": by_status.get("PENDING", 0),
        "active_count": by_status.get("ACTIVE", 0),
        "suspended_count": by_status.get("SUSPENDED", 0),
        "inactive_count": by_status.get("INACTIVE", 0),
        "rejected_count": by_status.get("REJECTED", 0),
        **counts,
    }


def team_registrations(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
    """Volunteers reporting to this supervisor, for the Approvals queue."""
    rows = db.execute(
        text(
            """
            SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.status,
                   v.created_at, v.department_id,
                   COALESCE(dm.department_name, v.department_name) AS department_name,
                   h.village_name, h.block_name, h.district_name
            FROM public.volunteer_registration v
            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
            WHERE v.supervisor_id = :me
            ORDER BY v.created_at DESC, v.volunteer_id DESC
            """
        ),
        {"me": supervisor_id},
    ).mappings().all()
    return [dict(r) for r in rows]


# Dashboard "Where your team works": each volunteer with their activity
# breakdown, in the same six metrics the volunteer app shows.
_ACTIVITY = [
    ("event_report", "events"), ("referral", "referrals"), ("sample_support", "samples"),
    ("awareness_activity", "awareness"), ("training_imparted", "imparted"),
    ("training_attended", "attended"),
]


def team_members(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.status,
                   v.department_id,
                   COALESCE(dm.department_name, v.department_name) AS department_name,
                   pr.profession_name AS designation,
                   h.village_name, d.district_name, h.block_name, st.state_name,
                   v.reg_latitude, v.reg_longitude
            FROM public.volunteer_registration v
            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
            LEFT JOIN public.profession_master pr ON pr.profession_id = v.profession_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = v.village_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            WHERE v.supervisor_id = :me
            ORDER BY v.volunteer_name, v.volunteer_id
            """
        ),
        {"me": supervisor_id},
    ).mappings().all()

    members = {
        r["volunteer_id"]: {
            **dict(r),
            "reg_latitude": float(r["reg_latitude"]) if r.get("reg_latitude") is not None else None,
            "reg_longitude": float(r["reg_longitude"]) if r.get("reg_longitude") is not None else None,
            "activity": {"events": 0, "referrals": 0, "samples": 0,
                         "awareness": 0, "imparted": 0, "attended": 0},
        }
        for r in rows
    }
    ids = list(members.keys())
    if ids:
        for tbl, metric in _ACTIVITY:
            for vid, n in db.execute(
                text(f"SELECT volunteer_id, count(*) FROM public.{tbl} WHERE volunteer_id = ANY(:ids) GROUP BY volunteer_id"),
                {"ids": ids},
            ):
                if vid in members:
                    members[vid]["activity"][metric] = n
        # Exact referral counts from referral table only
    return list(members.values())


# action -> new status. approve/reinstate make the volunteer ACTIVE.
STATUS_FOR_ACTION = {
    "approve": "ACTIVE", "reinstate": "ACTIVE", "reject": "REJECTED",
    "deactivate": "INACTIVE", "suspend": "SUSPENDED",
}


def set_volunteer_status(
    db: Session, *, supervisor_id: int, volunteer_id: int, new_status: str, remarks: str | None
) -> dict[str, Any] | None:
    """Update a volunteer's status, only if they report to this supervisor.
    Returns the updated row, or None if the volunteer is not on the team."""
    approved = new_status == "ACTIVE"
    row = db.execute(
        text(
            """
            UPDATE public.volunteer_registration
               SET status = :status,
                   status_remarks = :remarks,
                   approved_by = CASE WHEN :approved THEN :me ELSE approved_by END,
                   approved_at = CASE WHEN :approved THEN CURRENT_TIMESTAMP ELSE approved_at END
             WHERE volunteer_id = :vid AND supervisor_id = :me
            RETURNING volunteer_id, volunteer_code, volunteer_name, status
            """
        ),
        {"status": new_status, "remarks": remarks, "approved": approved,
         "me": supervisor_id, "vid": volunteer_id},
    ).mappings().one_or_none()
    if row:
        db.commit()
        return dict(row)
    db.rollback()
    return None


def is_eligible(
    db: Session,
    *,
    supervisor_id: int,
    department_id: int | None = None,
    department_name: str | None = None,
    state_lgd_code: int,
    district_lgd_code: int,
) -> bool:
    where_clauses = [
        "s.supervisor_id = :supervisor_id",
        "s.is_active",
        "s.state_lgd_code = :state_lgd_code",
        "s.district_lgd_code = :district_lgd_code",
    ]
    params: dict[str, Any] = {
        "supervisor_id": supervisor_id,
        "state_lgd_code": state_lgd_code,
        "district_lgd_code": district_lgd_code,
    }

    if department_id is not None:
        where_clauses.append("s.department_id = :department_id")
        params["department_id"] = department_id
    elif department_name:
        where_clauses.append("TRIM(s.department_name) = TRIM(:department_name)")
        params["department_name"] = department_name

    where_sql = " AND ".join(where_clauses)
    query = text(f"SELECT 1 FROM public.cohv_supervisor s WHERE {where_sql}")
    return db.execute(query, params).scalar_one_or_none() is not None


def get_team_volunteer_ids(db: Session, supervisor_id: int) -> list[int]:
    return list(db.execute(
        text("SELECT volunteer_id FROM public.volunteer_registration WHERE supervisor_id = :me"),
        {"me": supervisor_id},
    ).scalars())


def team_alerts(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
    team_ids = get_team_volunteer_ids(db, supervisor_id)
    if not team_ids:
        return []

    rows = db.execute(
        text(
            """
            SELECT a.alert_id, a.alert_code, a.volunteer_id, a.description,
                   a.action_taken, a.closure_status, a.current_stage,
                   COALESCE(NULLIF(a.event_category, ''), ac.alert_category_name) AS alert_name,
                   a.risk_level AS severity, dm.department_name AS current_owner,
                   a.alert_date, a.created_at,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name, h.block_name, h.district_name
            FROM public.alert a
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.alert_category_master ac ON ac.alert_category_id = a.alert_category_id
            LEFT JOIN public.department_master dm ON dm.department_id = a.department_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            WHERE a.volunteer_id = ANY(:ids)
            ORDER BY a.created_at DESC, a.alert_id DESC
            """
        ),
        {"ids": team_ids},
    ).mappings().all()

    return [dict(r) for r in rows]


def set_alert_status(
    db: Session, *, supervisor_id: int, alert_id: int, action: str, remarks: str | None
) -> dict[str, Any] | None:
    team_ids = get_team_volunteer_ids(db, supervisor_id)
    if not team_ids:
        return None

    if action == "escalate":
        new_status = "ESCALATED"
        new_stage = "DISTRICT"
    elif action in ("resolve", "close"):
        new_status = "CLOSED"
        new_stage = "SUPERVISOR"
    else:
        new_status = "OPEN"
        new_stage = "SUPERVISOR"

    row = db.execute(
        text(
            """
            UPDATE public.alert
               SET closure_status = :status,
                   current_stage = :stage,
                   closed_at = CASE WHEN :status = 'CLOSED' THEN CURRENT_TIMESTAMP ELSE closed_at END,
                   updated_at = CURRENT_TIMESTAMP
             WHERE alert_id = :aid AND volunteer_id IN (
                 SELECT volunteer_id FROM public.volunteer_registration WHERE supervisor_id = :me
             )
            RETURNING alert_id, alert_code, closure_status
            """
        ),
        {"status": new_status, "stage": new_stage, "aid": alert_id, "me": supervisor_id},
    ).mappings().one_or_none()

    if row:
        db.commit()
        return dict(row)
    db.rollback()
    return None


def team_verifications(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
    team_ids = get_team_volunteer_ids(db, supervisor_id)
    if not team_ids:
        return []

    items = []

    # 1. event_report
    evts = db.execute(
        text(
            """
            SELECT e.event_report_id AS record_id, e.event_report_code AS record_code,
                   'event_report' AS record_type,
                   CASE 
                       WHEN LOWER(COALESCE(e.sector_code, '')) = 'environment' THEN 'Environmental event'
                       WHEN LOWER(COALESCE(e.sector_code, '')) = 'animal' THEN 'Animal health event'
                       WHEN LOWER(COALESCE(e.sector_code, '')) = 'wildlife' THEN 'Wildlife event'
                       ELSE 'Human health visit'
                   END AS type_label,
                   e.volunteer_id, e.event_date AS record_date,
                   COALESCE(e.captured_at, e.created_at) AS captured_at,
                   e.created_at,
                   e.verification_status,
                   COALESCE(e.description, e.purpose_of_visit, 'Visit Report') AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name
            FROM public.event_report e
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = e.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = e.village_lgd_code
            WHERE e.volunteer_id = ANY(:ids)
            ORDER BY COALESCE(e.captured_at, e.created_at) DESC
            """
        ),
        {"ids": team_ids},
    ).mappings().all()
    items.extend([dict(r) for r in evts])

    # 2. referral
    refs = db.execute(
        text(
            """
            SELECT r.referral_id AS record_id, r.referral_code AS record_code,
                   'referral' AS record_type, 'Referral' AS type_label,
                   r.volunteer_id, r.referral_date AS record_date,
                   COALESCE(r.captured_at, r.created_at) AS captured_at,
                   r.created_at,
                   r.verification_status,
                   COALESCE(r.reason, 'Patient Referral') AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name
            FROM public.referral r
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = r.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = r.village_lgd_code
            WHERE r.volunteer_id = ANY(:ids)
            ORDER BY COALESCE(r.captured_at, r.created_at) DESC
            """
        ),
        {"ids": team_ids},
    ).mappings().all()
    items.extend([dict(r) for r in refs])

    # 3. awareness_activity
    awrs = db.execute(
        text(
            """
            SELECT a.awareness_id AS record_id, a.awareness_code AS record_code,
                   'awareness_activity' AS record_type, 'Community awareness' AS type_label,
                   a.volunteer_id, a.activity_date AS record_date,
                   COALESCE(a.captured_at, a.created_at) AS captured_at,
                   a.created_at,
                   a.verification_status,
                   CONCAT('Awareness session - ', COALESCE(a.people_reached, 0), ' people reached') AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name
            FROM public.awareness_activity a
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            WHERE a.volunteer_id = ANY(:ids)
            ORDER BY COALESCE(a.captured_at, a.created_at) DESC
            """
        ),
        {"ids": team_ids},
    ).mappings().all()
    items.extend([dict(r) for r in awrs])

    # 4. sample_support
    samps = db.execute(
        text(
            """
            SELECT s.sample_id AS record_id, s.sample_code AS record_code,
                   'sample_support' AS record_type, 'Sample collection' AS type_label,
                   s.volunteer_id, s.sample_date AS record_date,
                   COALESCE(s.captured_at, s.created_at) AS captured_at,
                   s.created_at,
                   s.verification_status,
                   CONCAT('Sample collection - count: ', COALESCE(s.sample_count, 1)) AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name
            FROM public.sample_support s
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = s.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = s.village_lgd_code
            WHERE s.volunteer_id = ANY(:ids)
            ORDER BY COALESCE(s.captured_at, s.created_at) DESC
            """
        ),
        {"ids": team_ids},
    ).mappings().all()
    items.extend([dict(r) for r in samps])

    additional_types = (
        ("training_attended", "Training attended", "training_date", "t.key_points"),
        ("training_imparted", "Training imparted", "training_date", "t.remarks"),
        ("meeting_attended", "Meeting attended", "meeting_date", "t.remarks"),
        ("success_story", "Success story", "story_date", "t.title"),
        ("area_coverage", "Area coverage", "period_from", "NULL"),
    )
    for record_type, label, date_column, summary in additional_types:
        rows = db.execute(
            text(f"""
                SELECT t.{TABLE_PK_MAP[record_type]} AS record_id,
                       t.{TABLE_CODE_MAP[record_type]} AS record_code,
                       :record_type AS record_type, :label AS type_label,
                       t.volunteer_id, t.{date_column} AS record_date,
                       COALESCE(t.captured_at, t.created_at) AS captured_at,
                       t.created_at, t.verification_status, {summary} AS summary,
                       v.volunteer_name, v.volunteer_code
                FROM public.{record_type} t
                JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
                WHERE t.volunteer_id = ANY(:ids)
            """),
            {"ids": team_ids, "record_type": record_type, "label": label},
        ).mappings()
        items.extend(dict(row) for row in rows)

    # sort overall by captured_at / created_at desc
    items.sort(key=lambda x: str(x.get("captured_at") or x.get("created_at") or ""), reverse=True)

    # Attach attachments, photos, videos, documents to each verification item
    from app.common import attachments
    type_map = {
        "event_report": "EVENT_REPORT",
        "referral": "REFERRAL",
        "awareness_activity": "AWARENESS_ACTIVITY",
        "sample_support": "SAMPLE_SUPPORT",
        "training_attended": "TRAINING_ATTENDED",
        "training_imparted": "TRAINING_IMPARTED",
        "success_story": "SUCCESS_STORY",
    }
    for rec_type, ent_type in type_map.items():
        sub_items = [it for it in items if it.get("record_type") == rec_type]
        if sub_items:
            attachments.attach_to_items(db, ent_type, sub_items, "record_id")

    return items


# Per-record-type extra lookups to resolve FK id columns into readable names for
# the full-detail view. Each entry: (source_column, master_table, id_column,
# name_column, output_key, is_array).
_DETAIL_LOOKUPS: dict[str, list[tuple]] = {
    "event_report": [
        ("event_type_id", "event_type_master", "event_type_id", "event_type_name", "event_type", False),
        ("population_type_id", "population_type_master", "population_type_id", "population_type_name", "population_type", False),
        ("subcategory_id", "population_subcategory_master", "subcategory_id", "subcategory_name", "population_subcategory", False),
    ],
    "referral": [
        ("referral_facility_id", "referral_facility_master", "referral_facility_id", "referral_facility_name", "referral_facility", False),
    ],
    "awareness_activity": [
        ("awareness_activity_id", "awareness_activity_master", "awareness_activity_id", "awareness_activity_name", "awareness_activity", False),
        ("awareness_topic_id", "awareness_topic_master", "awareness_topic_id", "awareness_topic_name", "awareness_topics", True),
        ("department_id", "department_master", "department_id", "department_name", "departments", True),
    ],
    "sample_support": [
        ("sample_type_id", "sample_type_master", "sample_type_id", "sample_type_name", "sample_type", False),
    ],
}


def get_verification_detail(
    db: Session,
    *,
    supervisor_id: int,
    record_type: str,
    record_id: int,
) -> dict[str, Any] | None:
    """Full volunteer-entered detail for one field record, with FK ids resolved to
    readable names, restricted to the signed-in supervisor's own team."""
    if record_type not in TABLE_PK_MAP:
        return None
    team_ids = get_team_volunteer_ids(db, supervisor_id)
    if not team_ids:
        return None

    pk_col = TABLE_PK_MAP[record_type]
    code_col = TABLE_CODE_MAP[record_type]

    row = db.execute(
        text(
            f"""
            SELECT * FROM public.{record_type}
            WHERE {pk_col} = :rid AND volunteer_id = ANY(:ids)
            """
        ),
        {"rid": record_id, "ids": team_ids},
    ).mappings().one_or_none()
    if row is None:
        return None
    detail: dict[str, Any] = dict(row)
    detail["record_id"] = detail.get(pk_col)
    detail["record_code"] = detail.get(code_col)
    detail["record_type"] = record_type

    # volunteer
    vol = db.execute(
        text(
            "SELECT volunteer_name, volunteer_code FROM public.volunteer_registration WHERE volunteer_id = :vid"
        ),
        {"vid": detail.get("volunteer_id")},
    ).mappings().one_or_none()
    if vol:
        detail["volunteer_name"] = vol["volunteer_name"]
        detail["volunteer_code"] = vol["volunteer_code"]

    # geography
    if detail.get("village_lgd_code") is not None:
        geo = db.execute(
            text(
                """
                SELECT village_name, gram_panchayat_name, block_name, district_name, division_name
                FROM public.v_village_hierarchy WHERE village_lgd_code = :vc
                """
            ),
            {"vc": detail["village_lgd_code"]},
        ).mappings().one_or_none()
        if geo:
            detail.update(
                {
                    "village_name": geo["village_name"],
                    "gram_panchayat_name": geo["gram_panchayat_name"],
                    "block_name": geo["block_name"],
                    "district_name": geo["district_name"],
                    "division_name": geo["division_name"],
                }
            )

    # resolve FK lookups into readable names
    for src, tbl, idc, namec, outk, is_array in _DETAIL_LOOKUPS.get(record_type, []):
        val = detail.get(src)
        if val is None or (isinstance(val, (list, tuple)) and len(val) == 0):
            continue
        try:
            if is_array:
                ids = [int(x) for x in val]
                names = db.execute(
                    text(f"SELECT {idc} AS i, {namec} AS n FROM public.{tbl} WHERE {idc} = ANY(:ids)"),
                    {"ids": ids},
                ).mappings().all()
                name_by_id = {r["i"]: r["n"] for r in names}
                detail[outk] = [name_by_id.get(i, i) for i in ids]
            else:
                nm = db.execute(
                    text(f"SELECT {namec} AS n FROM public.{tbl} WHERE {idc} = :i"),
                    {"i": val},
                ).scalar_one_or_none()
                if nm is not None:
                    detail[outk] = nm
        except Exception:
            # never let a lookup failure break the detail view
            continue

    # linked referral's source event code, if any
    if record_type == "referral" and detail.get("event_report_id"):
        ecode = db.execute(
            text("""
                SELECT event_report_code FROM public.event_report
                WHERE event_report_id = :e AND volunteer_id = ANY(:ids)
            """),
            {"e": detail["event_report_id"], "ids": team_ids},
        ).scalar_one_or_none()
        if ecode:
            detail["linked_event_code"] = ecode

    # attachments (photos / videos / documents)
    from app.common import attachments as _att
    _type_map = {
        "event_report": "EVENT_REPORT",
        "referral": "REFERRAL",
        "awareness_activity": "AWARENESS_ACTIVITY",
        "sample_support": "SAMPLE_SUPPORT",
        "training_attended": "TRAINING_ATTENDED",
        "training_imparted": "TRAINING_IMPARTED",
        "success_story": "SUCCESS_STORY",
    }
    ent_type = _type_map.get(record_type)
    if ent_type:
        wrapper = [detail]
        _att.attach_to_items(db, ent_type, wrapper, "record_id")

    return detail


TABLE_PK_MAP = {
    "event_report": "event_report_id",
    "referral": "referral_id",
    "awareness_activity": "awareness_id",
    "sample_support": "sample_id",
    "training_attended": "training_attended_id",
    "training_imparted": "training_imparted_id",
    "meeting_attended": "meeting_id",
    "success_story": "story_id",
    "area_coverage": "coverage_id",
}

TABLE_CODE_MAP = {
    "event_report": "event_report_code",
    "referral": "referral_code",
    "awareness_activity": "awareness_code",
    "sample_support": "sample_code",
    "training_attended": "training_attended_code",
    "training_imparted": "training_imparted_code",
    "meeting_attended": "meeting_code",
    "success_story": "story_code",
    "area_coverage": "coverage_code",
}


def get_current_record_status(
    db: Session,
    *,
    supervisor_id: int,
    record_type: str,
    record_id: int,
) -> dict[str, Any] | None:
    if record_type not in TABLE_PK_MAP:
        return None
    team_ids = get_team_volunteer_ids(db, supervisor_id)
    if not team_ids:
        return None
    pk_col = TABLE_PK_MAP[record_type]
    code_col = TABLE_CODE_MAP[record_type]
    row = db.execute(
        text(
            f"""
            SELECT {pk_col} AS record_id, {code_col} AS record_code, verification_status
            FROM public.{record_type}
            WHERE {pk_col} = :rid AND volunteer_id = ANY(:ids)
            """
        ),
        {"rid": record_id, "ids": team_ids},
    ).mappings().one_or_none()
    return dict(row) if row else None


def set_verification_status(
    db: Session,
    *,
    supervisor_id: int,
    record_type: str,
    record_id: int,
    new_status: str,
    remarks: str | None,
) -> dict[str, Any] | None:
    if record_type not in TABLE_PK_MAP:
        return None

    team_ids = get_team_volunteer_ids(db, supervisor_id)
    if not team_ids:
        return None

    pk_col = TABLE_PK_MAP[record_type]
    code_col = TABLE_CODE_MAP[record_type]

    row = db.execute(
        text(
            f"""
            UPDATE public.{record_type}
               SET verification_status = :status,
                   updated_at = CURRENT_TIMESTAMP
             WHERE {pk_col} = :rid AND volunteer_id IN (
                 SELECT volunteer_id FROM public.volunteer_registration WHERE supervisor_id = :me
             )
            RETURNING {pk_col} AS record_id, {code_col} AS record_code, verification_status
            """
        ),
        {"status": new_status, "rid": record_id, "me": supervisor_id},
    ).mappings().one_or_none()

    if row:
        db.commit()
        return {**dict(row), "record_type": record_type}
    db.rollback()
    return None
