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

    received_params: dict[str, Any] = {"me": supervisor_id}
    received_sql = """
        SELECT count(DISTINCT a.alert_id)::int
        FROM public.alert a
        JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
        WHERE a.closure_status = 'OPEN'
          AND v.supervisor_id <> :me
          AND EXISTS (
              SELECT 1 FROM public.alert_escalation_log l
              WHERE l.alert_id = a.alert_id AND l.supervisor_id = :me
          )
    """
    if from_date is not None:
        received_sql += " AND a.alert_date >= :from_date"
        received_params["from_date"] = from_date
    if to_date is not None:
        received_sql += " AND a.alert_date <= :to_date"
        received_params["to_date"] = to_date
    received_alerts = db.execute(text(received_sql), received_params).scalar_one()

    unseen_sql = """
        SELECT count(DISTINCT a.alert_id)::int
        FROM public.alert a
        JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
        WHERE a.closure_status = 'OPEN'
          AND v.supervisor_id <> :me
          AND EXISTS (
              SELECT 1 FROM public.alert_escalation_log l
              WHERE l.alert_id = a.alert_id
                AND l.supervisor_id = :me
                AND l.seen_at IS NULL
          )
    """
    unseen_received_alerts = db.execute(text(unseen_sql), {"me": supervisor_id}).scalar_one()

    own_open_alerts = counts["open_alerts"]
    counts["open_alerts"] = own_open_alerts + received_alerts

    return {
        "team_total": len(team_ids),
        "pending_approvals": by_status.get("PENDING", 0),
        "active_count": by_status.get("ACTIVE", 0),
        "suspended_count": by_status.get("SUSPENDED", 0),
        "inactive_count": by_status.get("INACTIVE", 0),
        "rejected_count": by_status.get("REJECTED", 0),
        "own_open_alerts": own_open_alerts,
        "received_alerts": received_alerts,
        "unseen_received_alerts": unseen_received_alerts,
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


_STAGE_RANK = {
    "COHV": 0,
    "SUPERVISOR": 1,
    "DEPARTMENT": 2,
    "DISTRICT_AUTHORITY": 3,
    "STATE_AUTHORITY": 4,
    "RESPONSE": 5,
    "FOLLOW_UP": 6,
    "CLOSURE": 7,
}


def _find_accessible_alert(db: Session, supervisor_id: int, alert_id: int) -> dict[str, Any] | None:
    """Return alert + resolved geography if supervisor owns the volunteer OR received an escalation."""
    row = db.execute(
        text(
            """
            SELECT a.alert_id, a.alert_code, a.volunteer_id, a.current_stage,
                   a.closure_status, a.department_id,
                   COALESCE(h.state_lgd_code, v.state_lgd_code) AS state_lgd_code,
                   COALESCE(h.state_name, st.state_name) AS state_name,
                   COALESCE(h.district_lgd_code, v.district_lgd_code) AS district_lgd_code,
                   COALESCE(h.district_name, d.district_name) AS district_name
            FROM public.alert a
            JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            WHERE a.alert_id = :aid
              AND (
                  v.supervisor_id = :me
                  OR EXISTS (
                      SELECT 1 FROM public.alert_escalation_log l
                      WHERE l.alert_id = a.alert_id AND l.supervisor_id = :me
                  )
              )
            """
        ),
        {"aid": alert_id, "me": supervisor_id},
    ).mappings().one_or_none()
    return dict(row) if row else None


def _get_supervisor_department(db: Session, supervisor_id: int) -> tuple[int | None, str | None]:
    row = db.execute(
        text(
            """
            SELECT s.department_id, COALESCE(dm.department_name, s.department_name) AS department_name
            FROM public.cohv_supervisor s
            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
            WHERE s.supervisor_id = :me
            """
        ),
        {"me": supervisor_id},
    ).mappings().one_or_none()
    if not row:
        return None, None
    return row["department_id"], row["department_name"]


def mark_received_alerts_seen(db: Session, supervisor_id: int) -> int:
    result = db.execute(
        text(
            """
            UPDATE public.alert_escalation_log
               SET seen_at = CURRENT_TIMESTAMP
             WHERE supervisor_id = :me
               AND seen_at IS NULL
            """
        ),
        {"me": supervisor_id},
    )
    db.commit()
    return result.rowcount or 0


def team_alerts(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT a.alert_id, a.alert_code, a.volunteer_id, a.description,
                   a.action_taken, a.closure_status, a.current_stage, a.department_id,
                   COALESCE(NULLIF(a.event_category, ''), ac.alert_category_name) AS alert_name,
                   a.risk_level AS severity, dm.department_name AS current_owner,
                   a.alert_date, a.captured_at, a.created_at,
                   v.volunteer_name, v.volunteer_code,
                   COALESCE(h.state_lgd_code, v.state_lgd_code) AS state_lgd_code,
                   COALESCE(h.state_name, st.state_name) AS state_name,
                   COALESCE(h.district_lgd_code, v.district_lgd_code) AS district_lgd_code,
                   COALESCE(h.district_name, d.district_name) AS district_name,
                   h.block_name, h.village_name,
                   CASE WHEN v.supervisor_id = :me THEN 'OWN_TEAM' ELSE 'RECEIVED' END AS origin_scope,
                   EXISTS (
                       SELECT 1 FROM public.alert_escalation_log l
                       WHERE l.alert_id = a.alert_id
                         AND l.from_supervisor_id = :me
                         AND l.escalation_type IS NOT NULL
                   ) AS escalated_by_me,
                   COALESCE(esc.escalation_count, 0) AS escalation_count,
                   latest.escalation_type AS latest_escalation_type,
                   COALESCE(tdm.department_name, tadm.account_name, tsup.supervisor_name) AS latest_escalation_target,
                   COALESCE(fdm.department_name, fsup.department_name) AS escalated_from_department,
                   fsup.supervisor_name AS escalated_from_supervisor,
                   latest.action_at AS escalated_at
            FROM public.alert a
            JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.alert_category_master ac ON ac.alert_category_id = a.alert_category_id
            LEFT JOIN public.department_master dm ON dm.department_id = a.department_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN LATERAL (
                SELECT count(*)::int AS escalation_count
                FROM public.alert_escalation_log l
                WHERE l.alert_id = a.alert_id
            ) esc ON TRUE
            LEFT JOIN LATERAL (
                SELECT l.escalation_type, l.department_id, l.supervisor_id,
                       l.from_supervisor_id, l.target_admin_id, l.action_at
                FROM public.alert_escalation_log l
                WHERE l.alert_id = a.alert_id
                ORDER BY l.action_at DESC, l.escalation_id DESC
                LIMIT 1
            ) latest ON TRUE
            LEFT JOIN public.department_master tdm ON tdm.department_id = latest.department_id
            LEFT JOIN public.cohv_supervisor tsup ON tsup.supervisor_id = latest.supervisor_id
            LEFT JOIN public.master_admin_account tadm ON tadm.admin_id = latest.target_admin_id
            LEFT JOIN public.cohv_supervisor fsup ON fsup.supervisor_id = latest.from_supervisor_id
            LEFT JOIN public.department_master fdm ON fdm.department_id = fsup.department_id
            WHERE v.supervisor_id = :me
               OR EXISTS (
                   SELECT 1 FROM public.alert_escalation_log l
                   WHERE l.alert_id = a.alert_id AND l.supervisor_id = :me
               )
            ORDER BY a.created_at DESC, a.alert_id DESC
            """
        ),
        {"me": supervisor_id},
    ).mappings().all()

    return [dict(r) for r in rows]


def get_alert_escalation_targets(
    db: Session, supervisor_id: int, alert_id: int
) -> dict[str, Any] | None:
    alert = _find_accessible_alert(db, supervisor_id, alert_id)
    if not alert:
        return None

    sender_dept_id, sender_dept_name = _get_supervisor_department(db, supervisor_id)
    state_code = alert["state_lgd_code"]
    district_code = alert["district_lgd_code"]

    depts = db.execute(
        text(
            """
            SELECT department_id, department_name
            FROM public.department_master
            WHERE is_active = TRUE
              AND (:sender_dept IS NULL OR department_id <> :sender_dept)
            ORDER BY sort_order, department_name
            """
        ),
        {"sender_dept": sender_dept_id},
    ).mappings().all()

    sup_by_dept: dict[int, list[dict[str, Any]]] = {}
    if state_code is not None and district_code is not None:
        sup_rows = db.execute(
            text(
                """
                SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name,
                       s.designation, s.department_id
                FROM public.cohv_supervisor s
                WHERE s.is_active = TRUE
                  AND s.state_lgd_code = :st
                  AND s.district_lgd_code = :dt
                  AND s.department_id IS NOT NULL
                  AND s.supervisor_id <> :me
                ORDER BY s.supervisor_name, s.supervisor_id
                """
            ),
            {"st": state_code, "dt": district_code, "me": supervisor_id},
        ).mappings().all()
        for r in sup_rows:
            sup_by_dept.setdefault(r["department_id"], []).append({
                "supervisor_id": r["supervisor_id"],
                "supervisor_code": r["supervisor_code"],
                "supervisor_name": r["supervisor_name"],
                "designation": r["designation"],
            })

    department_targets = []
    for d in depts:
        matched = sup_by_dept.get(d["department_id"], [])
        department_targets.append({
            "department_id": d["department_id"],
            "department_name": d["department_name"],
            "supervisor_count": len(matched),
            "supervisors": matched,
        })

    district_nodal: list[dict[str, Any]] = []
    if district_code is not None:
        dn_rows = db.execute(
            text(
                """
                SELECT a.admin_id, a.account_name, a.email, d.district_name AS scope_label
                FROM public.master_admin_account a
                JOIN public.role_master r ON r.role_id = a.role_id
                LEFT JOIN public.district_master d ON d.district_lgd_code = a.district_lgd_code
                WHERE a.is_active = TRUE AND r.is_active = TRUE
                  AND r.role_code = 'DISTRICT_ADMIN'
                  AND a.district_lgd_code = :dt
                  AND (a.state_lgd_code IS NULL OR :st IS NULL OR a.state_lgd_code = :st)
                ORDER BY a.account_name, a.admin_id
                """
            ),
            {"dt": district_code, "st": state_code},
        ).mappings().all()
        district_nodal = [dict(r) for r in dn_rows]

    state_nodal: list[dict[str, Any]] = []
    if state_code is not None:
        sn_rows = db.execute(
            text(
                """
                SELECT a.admin_id, a.account_name, a.email, st.state_name AS scope_label
                FROM public.master_admin_account a
                JOIN public.role_master r ON r.role_id = a.role_id
                LEFT JOIN public.state_master st ON st.state_lgd_code = a.state_lgd_code
                WHERE a.is_active = TRUE AND r.is_active = TRUE
                  AND r.role_code = 'STATE_ADMIN'
                  AND a.state_lgd_code = :st
                ORDER BY a.account_name, a.admin_id
                """
            ),
            {"st": state_code},
        ).mappings().all()
        state_nodal = [dict(r) for r in sn_rows]

    return {
        "alert_id": alert["alert_id"],
        "alert_code": alert["alert_code"],
        "state_lgd_code": state_code,
        "state_name": alert["state_name"],
        "district_lgd_code": district_code,
        "district_name": alert["district_name"],
        "sender_department_id": sender_dept_id,
        "sender_department_name": sender_dept_name,
        "departments": department_targets,
        "district_nodal": district_nodal,
        "state_nodal": state_nodal,
    }


def get_alert_escalation_history(
    db: Session, supervisor_id: int, alert_id: int
) -> list[dict[str, Any]] | None:
    if not _find_accessible_alert(db, supervisor_id, alert_id):
        return None
    rows = db.execute(
        text(
            """
            SELECT l.escalation_id, l.stage, l.escalation_type, l.remarks, l.action_at,
                   fsup.supervisor_name AS from_supervisor_name,
                   COALESCE(fdm.department_name, fsup.department_name) AS from_department_name,
                   tdm.department_name AS target_department_name,
                   tsup.supervisor_name AS target_supervisor_name,
                   tadm.account_name AS target_admin_name
            FROM public.alert_escalation_log l
            LEFT JOIN public.cohv_supervisor fsup ON fsup.supervisor_id = l.from_supervisor_id
            LEFT JOIN public.department_master fdm ON fdm.department_id = fsup.department_id
            LEFT JOIN public.department_master tdm ON tdm.department_id = l.department_id
            LEFT JOIN public.cohv_supervisor tsup ON tsup.supervisor_id = l.supervisor_id
            LEFT JOIN public.master_admin_account tadm ON tadm.admin_id = l.target_admin_id
            WHERE l.alert_id = :aid
            ORDER BY l.action_at DESC, l.escalation_id DESC
            """
        ),
        {"aid": alert_id},
    ).mappings().all()
    return [dict(r) for r in rows]


def _pick_higher_stage(current_stage: str | None, next_stage: str) -> str:
    cur = (current_stage or "SUPERVISOR").upper()
    return next_stage if _STAGE_RANK.get(next_stage, 0) >= _STAGE_RANK.get(cur, 0) else cur


def _resolve_single_supervisor_target(
    db: Session,
    *,
    supervisor_id: int,
    state_code: int | None,
    district_code: int | None,
    dept_id: int,
    target_supervisor_id: int,
) -> dict[str, Any]:
    row = db.execute(
        text(
            """
            SELECT supervisor_id, supervisor_name
            FROM public.cohv_supervisor
            WHERE supervisor_id = :tsid
              AND is_active = TRUE
              AND department_id = :did
              AND (:st IS NULL OR state_lgd_code = :st)
              AND (:dt IS NULL OR district_lgd_code = :dt)
              AND supervisor_id <> :me
            """
        ),
        {"tsid": target_supervisor_id, "did": dept_id, "st": state_code, "dt": district_code, "me": supervisor_id},
    ).mappings().one_or_none()
    if not row:
        raise ValueError("Selected supervisor is not active in the chosen department and district.")
    return dict(row)


def set_alert_status(
    db: Session,
    *,
    supervisor_id: int,
    alert_id: int,
    action: str,
    remarks: str | None = None,
    escalation_type: str | None = None,
    department_ids: list[int] | None = None,
    department_name: str | None = None,
    target_supervisor_id: int | None = None,
) -> dict[str, Any] | None:
    alert = _find_accessible_alert(db, supervisor_id, alert_id)
    if not alert:
        return None

    if action in ("resolve", "close"):
        row = db.execute(
            text(
                """
                UPDATE public.alert
                   SET closure_status = 'CLOSED',
                       current_stage = 'CLOSURE',
                       closed_at = CURRENT_TIMESTAMP,
                       updated_at = CURRENT_TIMESTAMP
                 WHERE alert_id = :aid
                RETURNING alert_id, alert_code, closure_status, current_stage
                """
            ),
            {"aid": alert_id},
        ).mappings().one()
        db.execute(
            text(
                """
                INSERT INTO public.alert_escalation_log
                    (alert_id, stage, from_supervisor_id, remarks)
                VALUES (:aid, 'CLOSURE', :me, :remarks)
                """
            ),
            {"aid": alert_id, "me": supervisor_id, "remarks": remarks or "Alert closed by supervisor."},
        )
        db.commit()
        return {**dict(row), "escalations_created": 1, "summary_message": "Alert resolved and closed."}

    # Escalation flow (keeps closure_status = 'OPEN' so CHECK constraint is respected)
    esc_type = escalation_type or "INTER_DEPARTMENT"
    state_code = alert["state_lgd_code"]
    district_code = alert["district_lgd_code"]
    entries: list[dict[str, Any]] = []
    target_labels: list[str] = []
    primary_dept_id: int | None = None

    if esc_type == "INTER_DEPARTMENT":
        chosen_ids: list[int] = list(dict.fromkeys(department_ids or []))
        if not chosen_ids and department_name:
            found = db.execute(
                text(
                    """
                    SELECT department_id FROM public.department_master
                    WHERE is_active = TRUE AND lower(department_name) = lower(:name)
                    LIMIT 1
                    """
                ),
                {"name": department_name.strip()},
            ).scalar_one_or_none()
            if found is not None:
                chosen_ids = [int(found)]

        if not chosen_ids:
            raise ValueError("Please select at least one department to escalate to.")

        sender_dept_id, _ = _get_supervisor_department(db, supervisor_id)
        dept_rows = db.execute(
            text(
                """
                SELECT department_id, department_name
                FROM public.department_master
                WHERE is_active = TRUE AND department_id = ANY(:ids)
                """
            ),
            {"ids": chosen_ids},
        ).mappings().all()
        valid_depts = {r["department_id"]: r["department_name"] for r in dept_rows}
        if not valid_depts:
            raise ValueError("Selected department is invalid or inactive.")
        if sender_dept_id and all(did == sender_dept_id for did in valid_depts):
            raise ValueError("Choose a different department for inter-departmental escalation.")

        stage = "DEPARTMENT"
        non_self_ids = [did for did in chosen_ids if did in valid_depts and did != sender_dept_id]
        if len(non_self_ids) == 1:
            primary_dept_id = non_self_ids[0]

        for did in non_self_ids:
            dname = valid_depts[did]
            if target_supervisor_id is not None and len(non_self_ids) == 1:
                chosen_sup = _resolve_single_supervisor_target(
                    db,
                    supervisor_id=supervisor_id,
                    state_code=state_code,
                    district_code=district_code,
                    dept_id=did,
                    target_supervisor_id=target_supervisor_id,
                )
                target_labels.append(f"{chosen_sup['supervisor_name']} ({dname})")
                entries.append({
                    "stage": stage,
                    "escalation_type": esc_type,
                    "supervisor_id": chosen_sup["supervisor_id"],
                    "department_id": did,
                    "target_admin_id": None,
                    "remarks": remarks or f"Escalated to {chosen_sup['supervisor_name']} ({dname})",
                })
                continue
            target_labels.append(dname)
            sups = []
            if state_code is not None and district_code is not None:
                sups = db.execute(
                    text(
                        """
                        SELECT supervisor_id FROM public.cohv_supervisor
                        WHERE is_active = TRUE
                          AND state_lgd_code = :st
                          AND district_lgd_code = :dt
                          AND department_id = :did
                          AND supervisor_id <> :me
                        """
                    ),
                    {"st": state_code, "dt": district_code, "did": did, "me": supervisor_id},
                ).scalars().all()
            if sups:
                for sid in sups:
                    entries.append({
                        "stage": stage,
                        "escalation_type": esc_type,
                        "supervisor_id": sid,
                        "department_id": did,
                        "target_admin_id": None,
                        "remarks": remarks or f"Escalated to {dname} (same district)",
                    })
            else:
                entries.append({
                    "stage": stage,
                    "escalation_type": esc_type,
                    "supervisor_id": None,
                    "department_id": did,
                    "target_admin_id": None,
                    "remarks": remarks or f"Escalated to {dname} (no active supervisor in district)",
                })

    elif esc_type == "DISTRICT_NODAL":
        stage = "DISTRICT_AUTHORITY"
        admins = []
        if district_code is not None:
            admins = db.execute(
                text(
                    """
                    SELECT a.admin_id, a.account_name
                    FROM public.master_admin_account a
                    JOIN public.role_master r ON r.role_id = a.role_id
                    WHERE a.is_active = TRUE AND r.is_active = TRUE
                      AND r.role_code = 'DISTRICT_ADMIN'
                      AND a.district_lgd_code = :dt
                      AND (a.state_lgd_code IS NULL OR :st IS NULL OR a.state_lgd_code = :st)
                    """
                ),
                {"dt": district_code, "st": state_code},
            ).mappings().all()
        target_labels.append(f"District Nodal ({alert['district_name'] or 'district'})")
        if admins:
            for adm in admins:
                entries.append({
                    "stage": stage,
                    "escalation_type": esc_type,
                    "supervisor_id": None,
                    "department_id": None,
                    "target_admin_id": adm["admin_id"],
                    "remarks": remarks or f"Escalated to District Nodal ({adm['account_name']})",
                })
        else:
            entries.append({
                "stage": stage,
                "escalation_type": esc_type,
                "supervisor_id": None,
                "department_id": None,
                "target_admin_id": None,
                "remarks": remarks or f"Escalated to District Nodal ({alert['district_name'] or 'district'})",
            })

    elif esc_type == "STATE_NODAL":
        stage = "STATE_AUTHORITY"
        admins = []
        if state_code is not None:
            admins = db.execute(
                text(
                    """
                    SELECT a.admin_id, a.account_name
                    FROM public.master_admin_account a
                    JOIN public.role_master r ON r.role_id = a.role_id
                    WHERE a.is_active = TRUE AND r.is_active = TRUE
                      AND r.role_code = 'STATE_ADMIN'
                      AND a.state_lgd_code = :st
                    """
                ),
                {"st": state_code},
            ).mappings().all()
        target_labels.append(f"State Nodal ({alert['state_name'] or 'state'})")
        if admins:
            for adm in admins:
                entries.append({
                    "stage": stage,
                    "escalation_type": esc_type,
                    "supervisor_id": None,
                    "department_id": None,
                    "target_admin_id": adm["admin_id"],
                    "remarks": remarks or f"Escalated to State Nodal ({adm['account_name']})",
                })
        else:
            entries.append({
                "stage": stage,
                "escalation_type": esc_type,
                "supervisor_id": None,
                "department_id": None,
                "target_admin_id": None,
                "remarks": remarks or f"Escalated to State Nodal ({alert['state_name'] or 'state'})",
            })
    else:
        raise ValueError("Unsupported escalation type.")

    new_stage = _pick_higher_stage(alert["current_stage"], stage)
    row = db.execute(
        text(
            """
            UPDATE public.alert
               SET closure_status = 'OPEN',
                   current_stage = :stage,
                   notified_at = COALESCE(notified_at, CURRENT_TIMESTAMP),
                   department_id = COALESCE(:primary_dept_id, department_id),
                   updated_at = CURRENT_TIMESTAMP
             WHERE alert_id = :aid
            RETURNING alert_id, alert_code, closure_status, current_stage
            """
        ),
        {"stage": new_stage, "primary_dept_id": primary_dept_id, "aid": alert_id},
    ).mappings().one()

    for entry in entries:
        db.execute(
            text(
                """
                INSERT INTO public.alert_escalation_log
                    (alert_id, stage, escalation_type, from_supervisor_id, supervisor_id, department_id, target_admin_id, remarks)
                VALUES
                    (:aid, :stage, :esc_type, :me, :target_sup, :dept_id, :target_admin, :remarks)
                """
            ),
            {
                "aid": alert_id,
                "stage": entry["stage"],
                "esc_type": entry["escalation_type"],
                "me": supervisor_id,
                "target_sup": entry["supervisor_id"],
                "dept_id": entry["department_id"],
                "target_admin": entry["target_admin_id"],
                "remarks": entry["remarks"],
            },
        )

    db.commit()
    return {
        **dict(row),
        "escalations_created": len(entries),
        "summary_message": f"Alert escalated to {', '.join(target_labels)}.",
        "email_targets": {
            "escalation_type": esc_type,
            "target_supervisor_ids": [e["supervisor_id"] for e in entries if e["supervisor_id"]],
            "target_admin_ids": [e["target_admin_id"] for e in entries if e["target_admin_id"]],
            "remarks": remarks,
        },
    }


_VERIF_ENTITY_TYPE_MAP = {
    "event_report": "EVENT_REPORT",
    "referral": "REFERRAL",
    "awareness_activity": "AWARENESS_ACTIVITY",
    "sample_support": "SAMPLE_SUPPORT",
    "training_attended": "TRAINING_ATTENDED",
    "training_imparted": "TRAINING_IMPARTED",
    "meeting_attended": "MEETING_ATTENDED",
    "success_story": "SUCCESS_STORY",
    "area_coverage": "AREA_COVERAGE",
}
_VERIF_TYPE_BY_ENTITY = {v: k for k, v in _VERIF_ENTITY_TYPE_MAP.items()}


def _build_geo_escalation_targets(
    db: Session,
    supervisor_id: int,
    state_code: int | None,
    district_code: int | None,
) -> tuple[int | None, str | None, list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Shared target lookup: same-district other-dept supervisors, District Nodal, State Nodal."""
    sender_dept_id, sender_dept_name = _get_supervisor_department(db, supervisor_id)
    depts = db.execute(
        text(
            """
            SELECT department_id, department_name
            FROM public.department_master
            WHERE is_active = TRUE
              AND (:sender_dept IS NULL OR department_id <> :sender_dept)
            ORDER BY sort_order, department_name
            """
        ),
        {"sender_dept": sender_dept_id},
    ).mappings().all()

    sup_by_dept: dict[int, list[dict[str, Any]]] = {}
    if state_code is not None and district_code is not None:
        sup_rows = db.execute(
            text(
                """
                SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name,
                       s.designation, s.department_id
                FROM public.cohv_supervisor s
                WHERE s.is_active = TRUE
                  AND s.state_lgd_code = :st
                  AND s.district_lgd_code = :dt
                  AND s.department_id IS NOT NULL
                  AND s.supervisor_id <> :me
                ORDER BY s.supervisor_name, s.supervisor_id
                """
            ),
            {"st": state_code, "dt": district_code, "me": supervisor_id},
        ).mappings().all()
        for r in sup_rows:
            sup_by_dept.setdefault(r["department_id"], []).append({
                "supervisor_id": r["supervisor_id"],
                "supervisor_code": r["supervisor_code"],
                "supervisor_name": r["supervisor_name"],
                "designation": r["designation"],
            })

    department_targets = [
        {
            "department_id": d["department_id"],
            "department_name": d["department_name"],
            "supervisor_count": len(sup_by_dept.get(d["department_id"], [])),
            "supervisors": sup_by_dept.get(d["department_id"], []),
        }
        for d in depts
    ]

    district_nodal: list[dict[str, Any]] = []
    if district_code is not None:
        district_nodal = [
            dict(r)
            for r in db.execute(
                text(
                    """
                    SELECT a.admin_id, a.account_name, a.email, d.district_name AS scope_label
                    FROM public.master_admin_account a
                    JOIN public.role_master r ON r.role_id = a.role_id
                    LEFT JOIN public.district_master d ON d.district_lgd_code = a.district_lgd_code
                    WHERE a.is_active = TRUE AND r.is_active = TRUE
                      AND r.role_code = 'DISTRICT_ADMIN'
                      AND a.district_lgd_code = :dt
                      AND (a.state_lgd_code IS NULL OR :st IS NULL OR a.state_lgd_code = :st)
                    ORDER BY a.account_name, a.admin_id
                    """
                ),
                {"dt": district_code, "st": state_code},
            ).mappings().all()
        ]

    state_nodal: list[dict[str, Any]] = []
    if state_code is not None:
        state_nodal = [
            dict(r)
            for r in db.execute(
                text(
                    """
                    SELECT a.admin_id, a.account_name, a.email, st.state_name AS scope_label
                    FROM public.master_admin_account a
                    JOIN public.role_master r ON r.role_id = a.role_id
                    LEFT JOIN public.state_master st ON st.state_lgd_code = a.state_lgd_code
                    WHERE a.is_active = TRUE AND r.is_active = TRUE
                      AND r.role_code = 'STATE_ADMIN'
                      AND a.state_lgd_code = :st
                    ORDER BY a.account_name, a.admin_id
                    """
                ),
                {"st": state_code},
            ).mappings().all()
        ]

    return sender_dept_id, sender_dept_name, department_targets, district_nodal, state_nodal


def _fetch_single_verification_item(
    db: Session, record_type: str, record_id: int
) -> dict[str, Any] | None:
    """Load one summary row for a record received via inter-department escalation."""
    if record_type not in TABLE_PK_MAP:
        return None
    pk_col = TABLE_PK_MAP[record_type]
    code_col = TABLE_CODE_MAP[record_type]
    if record_type == "event_report":
        sql = f"""
            SELECT e.{pk_col} AS record_id, e.{code_col} AS record_code,
                   'event_report' AS record_type,
                   CASE
                       WHEN LOWER(COALESCE(e.sector_code, '')) = 'environment' THEN 'Environmental event'
                       WHEN LOWER(COALESCE(e.sector_code, '')) = 'animal' THEN 'Animal health event'
                       WHEN LOWER(COALESCE(e.sector_code, '')) = 'wildlife' THEN 'Wildlife event'
                       ELSE 'Human health visit'
                   END AS type_label,
                   COALESCE(et.event_type_name, e.event_type_other) AS record_title,
                   e.volunteer_id, e.event_date AS record_date,
                   COALESCE(e.captured_at, e.created_at) AS captured_at,
                   e.created_at, e.verification_status,
                   COALESCE(e.description, e.purpose_of_visit, 'Visit Report') AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name, h.district_name, h.state_name
            FROM public.event_report e
            LEFT JOIN public.event_type_master et ON et.event_type_id = e.event_type_id
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = e.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = e.village_lgd_code
            WHERE e.{pk_col} = :rid
        """
    elif record_type == "referral":
        sql = f"""
            SELECT r.{pk_col} AS record_id, r.{code_col} AS record_code,
                   'referral' AS record_type, 'Referral' AS type_label,
                   f.referral_facility_name AS record_title,
                   r.volunteer_id, r.referral_date AS record_date,
                   COALESCE(r.captured_at, r.created_at) AS captured_at,
                   r.created_at, r.verification_status,
                   COALESCE(r.reason, 'Patient Referral') AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name, h.district_name, h.state_name
            FROM public.referral r
            LEFT JOIN public.referral_facility_master f ON f.referral_facility_id = r.referral_facility_id
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = r.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = r.village_lgd_code
            WHERE r.{pk_col} = :rid
        """
    elif record_type == "awareness_activity":
        sql = f"""
            SELECT a.{pk_col} AS record_id, a.{code_col} AS record_code,
                   'awareness_activity' AS record_type, 'Community awareness' AS type_label,
                   am.awareness_activity_name AS record_title,
                   a.volunteer_id, a.activity_date AS record_date,
                   COALESCE(a.captured_at, a.created_at) AS captured_at,
                   a.created_at, a.verification_status,
                   CONCAT('Awareness session - ', COALESCE(a.people_reached, 0), ' people reached') AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name, h.district_name, h.state_name
            FROM public.awareness_activity a
            LEFT JOIN public.awareness_activity_master am ON am.awareness_activity_id = a.awareness_activity_id
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            WHERE a.{pk_col} = :rid
        """
    elif record_type == "sample_support":
        sql = f"""
            SELECT s.{pk_col} AS record_id, s.{code_col} AS record_code,
                   'sample_support' AS record_type, 'Sample collection' AS type_label,
                   sm.sample_type_name AS record_title,
                   s.volunteer_id, s.sample_date AS record_date,
                   COALESCE(s.captured_at, s.created_at) AS captured_at,
                   s.created_at, s.verification_status,
                   CONCAT('Sample collection - count: ', COALESCE(s.sample_count, 1)) AS summary,
                   v.volunteer_name, v.volunteer_code,
                   h.village_name, h.district_name, h.state_name
            FROM public.sample_support s
            LEFT JOIN public.sample_type_master sm ON sm.sample_type_id = s.sample_type_id
            LEFT JOIN public.volunteer_registration v ON v.volunteer_id = s.volunteer_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = s.village_lgd_code
            WHERE s.{pk_col} = :rid
        """
    elif record_type in ("training_attended", "training_imparted"):
        label = "Training attended" if record_type == "training_attended" else "Training imparted"
        summary_expr = "t.key_points" if record_type == "training_attended" else "t.remarks"
        village_expr = "t.venue" if record_type == "training_attended" else "NULL"
        sql = f"""
            SELECT t.{pk_col} AS record_id, t.{code_col} AS record_code,
                   '{record_type}' AS record_type, '{label}' AS type_label,
                   tm.training_name AS record_title,
                   t.volunteer_id, t.training_date AS record_date,
                   COALESCE(t.captured_at, t.created_at) AS captured_at,
                   t.created_at, t.verification_status, {summary_expr} AS summary,
                   v.volunteer_name, v.volunteer_code,
                   {village_expr} AS village_name, d.district_name, st.state_name
            FROM public.{record_type} t
            JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
            LEFT JOIN public.training_master tm ON tm.training_id = t.training_id
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            WHERE t.{pk_col} = :rid
        """
    elif record_type == "success_story":
        sql = f"""
            SELECT t.{pk_col} AS record_id, t.{code_col} AS record_code,
                   'success_story' AS record_type, 'Success story' AS type_label,
                   t.title AS record_title,
                   t.volunteer_id, t.story_date AS record_date,
                   COALESCE(t.captured_at, t.created_at) AS captured_at,
                   t.created_at, t.verification_status, t.title AS summary,
                   v.volunteer_name, v.volunteer_code,
                   t.location_text AS village_name, d.district_name, st.state_name
            FROM public.success_story t
            JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            WHERE t.{pk_col} = :rid
        """
    else:
        meta = {
            "meeting_attended": ("Meeting attended", "meeting_date", "t.remarks"),
            "area_coverage": ("Area coverage", "period_from", "NULL"),
        }
        label, date_col, summary_expr = meta[record_type]
        sql = f"""
            SELECT t.{pk_col} AS record_id, t.{code_col} AS record_code,
                   '{record_type}' AS record_type, '{label}' AS type_label,
                   {summary_expr} AS record_title,
                   t.volunteer_id, t.{date_col} AS record_date,
                   COALESCE(t.captured_at, t.created_at) AS captured_at,
                   t.created_at, t.verification_status, {summary_expr} AS summary,
                   v.volunteer_name, v.volunteer_code,
                   NULL AS village_name, d.district_name, st.state_name
            FROM public.{record_type} t
            JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            WHERE t.{pk_col} = :rid
        """
    row = db.execute(text(sql), {"rid": record_id}).mappings().one_or_none()
    return dict(row) if row else None


def _attach_verification_log_meta(
    db: Session, supervisor_id: int, items: list[dict[str, Any]]
) -> None:
    if not items:
        return
    pairs = list({
        (_VERIF_ENTITY_TYPE_MAP[it["record_type"]], int(it["record_id"]))
        for it in items
        if it.get("record_type") in _VERIF_ENTITY_TYPE_MAP
    })
    if not pairs:
        return
    entity_types = list({p[0] for p in pairs})
    entity_ids = list({p[1] for p in pairs})
    rows = db.execute(
        text(
            """
            SELECT l.entity_type, l.entity_id, l.to_status, l.escalation_type,
                   l.supervisor_id AS from_sup_id, l.target_supervisor_id,
                   l.target_department_id, l.target_admin_id, l.remarks, l.changed_at,
                   COALESCE(fdm.department_name, fsup.department_name) AS from_department_name,
                   tdm.department_name AS target_department_name,
                   tsup.supervisor_name AS target_supervisor_name,
                   tadm.account_name AS target_admin_name
            FROM public.record_verification_log l
            LEFT JOIN public.cohv_supervisor fsup ON fsup.supervisor_id = l.supervisor_id
            LEFT JOIN public.department_master fdm ON fdm.department_id = fsup.department_id
            LEFT JOIN public.department_master tdm ON tdm.department_id = l.target_department_id
            LEFT JOIN public.cohv_supervisor tsup ON tsup.supervisor_id = l.target_supervisor_id
            LEFT JOIN public.master_admin_account tadm ON tadm.admin_id = l.target_admin_id
            WHERE l.entity_type = ANY(:etypes) AND l.entity_id = ANY(:eids)
            ORDER BY l.changed_at DESC, l.verification_log_id DESC
            """
        ),
        {"etypes": entity_types, "eids": entity_ids},
    ).mappings().all()

    by_key: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for r in rows:
        by_key.setdefault((r["entity_type"], int(r["entity_id"])), []).append(dict(r))

    for it in items:
        key = (_VERIF_ENTITY_TYPE_MAP.get(it["record_type"], ""), int(it["record_id"]))
        logs = by_key.get(key, [])
        esc_logs = [l for l in logs if l["escalation_type"]]
        latest_esc = esc_logs[0] if esc_logs else None
        it["escalation_count"] = len(esc_logs)
        it["escalated_by_me"] = any(l["from_sup_id"] == supervisor_id for l in esc_logs)
        it["latest_escalation_type"] = latest_esc["escalation_type"] if latest_esc else None
        it["latest_escalation_target"] = (
            (latest_esc["target_department_name"] or latest_esc["target_admin_name"] or latest_esc["target_supervisor_name"])
            if latest_esc else None
        )
        it["escalated_from_department"] = latest_esc["from_department_name"] if latest_esc else None
        it["latest_remarks"] = logs[0]["remarks"] if logs else None


def team_verifications(db: Session, supervisor_id: int) -> list[dict[str, Any]]:
    team_ids = get_team_volunteer_ids(db, supervisor_id)
    items: list[dict[str, Any]] = []

    if team_ids:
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
                       COALESCE(et.event_type_name, e.event_type_other) AS record_title,
                       e.volunteer_id, e.event_date AS record_date,
                       COALESCE(e.captured_at, e.created_at) AS captured_at,
                       e.created_at,
                       e.verification_status,
                       COALESCE(e.description, e.purpose_of_visit, 'Visit Report') AS summary,
                       v.volunteer_name, v.volunteer_code,
                       h.village_name, h.district_name, h.state_name
                FROM public.event_report e
                LEFT JOIN public.event_type_master et ON et.event_type_id = e.event_type_id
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
                       f.referral_facility_name AS record_title,
                       r.volunteer_id, r.referral_date AS record_date,
                       COALESCE(r.captured_at, r.created_at) AS captured_at,
                       r.created_at,
                       r.verification_status,
                       COALESCE(r.reason, 'Patient Referral') AS summary,
                       v.volunteer_name, v.volunteer_code,
                       h.village_name, h.district_name, h.state_name
                FROM public.referral r
                LEFT JOIN public.referral_facility_master f ON f.referral_facility_id = r.referral_facility_id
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
                       am.awareness_activity_name AS record_title,
                       a.volunteer_id, a.activity_date AS record_date,
                       COALESCE(a.captured_at, a.created_at) AS captured_at,
                       a.created_at,
                       a.verification_status,
                       CONCAT('Awareness session - ', COALESCE(a.people_reached, 0), ' people reached') AS summary,
                       v.volunteer_name, v.volunteer_code,
                       h.village_name, h.district_name, h.state_name
                FROM public.awareness_activity a
                LEFT JOIN public.awareness_activity_master am ON am.awareness_activity_id = a.awareness_activity_id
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
                       sm.sample_type_name AS record_title,
                       s.volunteer_id, s.sample_date AS record_date,
                       COALESCE(s.captured_at, s.created_at) AS captured_at,
                       s.created_at,
                       s.verification_status,
                       CONCAT('Sample collection - count: ', COALESCE(s.sample_count, 1)) AS summary,
                       v.volunteer_name, v.volunteer_code,
                       h.village_name, h.district_name, h.state_name
                FROM public.sample_support s
                LEFT JOIN public.sample_type_master sm ON sm.sample_type_id = s.sample_type_id
                LEFT JOIN public.volunteer_registration v ON v.volunteer_id = s.volunteer_id
                LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = s.village_lgd_code
                WHERE s.volunteer_id = ANY(:ids)
                ORDER BY COALESCE(s.captured_at, s.created_at) DESC
                """
            ),
            {"ids": team_ids},
        ).mappings().all()
        items.extend([dict(r) for r in samps])

        # 5. training_attended & training_imparted
        for record_type, label, summary_expr, village_expr in (
            ("training_attended", "Training attended", "t.key_points", "t.venue"),
            ("training_imparted", "Training imparted", "t.remarks", "NULL"),
        ):
            rows = db.execute(
                text(f"""
                    SELECT t.{TABLE_PK_MAP[record_type]} AS record_id,
                           t.{TABLE_CODE_MAP[record_type]} AS record_code,
                           :record_type AS record_type, :label AS type_label,
                           tm.training_name AS record_title,
                           t.volunteer_id, t.training_date AS record_date,
                           COALESCE(t.captured_at, t.created_at) AS captured_at,
                           t.created_at, t.verification_status, {summary_expr} AS summary,
                           v.volunteer_name, v.volunteer_code,
                           {village_expr} AS village_name, d.district_name, st.state_name
                    FROM public.{record_type} t
                    JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
                    LEFT JOIN public.training_master tm ON tm.training_id = t.training_id
                    LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
                    LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
                    WHERE t.volunteer_id = ANY(:ids)
                """),
                {"ids": team_ids, "record_type": record_type, "label": label},
            ).mappings()
            items.extend(dict(row) for row in rows)

        # 6. success_story
        stories = db.execute(
            text("""
                SELECT t.story_id AS record_id, t.story_code AS record_code,
                       'success_story' AS record_type, 'Success story' AS type_label,
                       t.title AS record_title,
                       t.volunteer_id, t.story_date AS record_date,
                       COALESCE(t.captured_at, t.created_at) AS captured_at,
                       t.created_at, t.verification_status, t.title AS summary,
                       v.volunteer_name, v.volunteer_code,
                       t.location_text AS village_name, d.district_name, st.state_name
                FROM public.success_story t
                JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
                LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
                LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
                WHERE t.volunteer_id = ANY(:ids)
            """),
            {"ids": team_ids},
        ).mappings()
        items.extend(dict(row) for row in stories)

        # 7. remaining types
        for record_type, label, date_column, summary in (
            ("meeting_attended", "Meeting attended", "meeting_date", "t.remarks"),
            ("area_coverage", "Area coverage", "period_from", "NULL"),
        ):
            rows = db.execute(
                text(f"""
                    SELECT t.{TABLE_PK_MAP[record_type]} AS record_id,
                           t.{TABLE_CODE_MAP[record_type]} AS record_code,
                           :record_type AS record_type, :label AS type_label,
                           {summary} AS record_title,
                           t.volunteer_id, t.{date_column} AS record_date,
                           COALESCE(t.captured_at, t.created_at) AS captured_at,
                           t.created_at, t.verification_status, {summary} AS summary,
                           v.volunteer_name, v.volunteer_code,
                           NULL AS village_name, d.district_name, st.state_name
                    FROM public.{record_type} t
                    JOIN public.volunteer_registration v ON v.volunteer_id = t.volunteer_id
                    LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
                    LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
                    WHERE t.volunteer_id = ANY(:ids)
                """),
                {"ids": team_ids, "record_type": record_type, "label": label},
            ).mappings()
            items.extend(dict(row) for row in rows)

    for it in items:
        it["origin_scope"] = "OWN_TEAM"

    # Append records received via inter-department escalation
    seen_keys = {(it["record_type"], int(it["record_id"])) for it in items}
    received_rows = db.execute(
        text(
            """
            SELECT DISTINCT entity_type, entity_id
            FROM public.record_verification_log
            WHERE target_supervisor_id = :me
            """
        ),
        {"me": supervisor_id},
    ).mappings().all()
    for rr in received_rows:
        rt = _VERIF_TYPE_BY_ENTITY.get(rr["entity_type"])
        rid = int(rr["entity_id"])
        if not rt or (rt, rid) in seen_keys:
            continue
        extra = _fetch_single_verification_item(db, rt, rid)
        if extra:
            extra["origin_scope"] = "RECEIVED"
            items.append(extra)
            seen_keys.add((rt, rid))

    # Attach escalation & remarks metadata in one batch query
    _attach_verification_log_meta(db, supervisor_id, items)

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
    "training_attended": [
        ("training_id", "training_master", "training_id", "training_name", "training_name", False),
    ],
    "training_imparted": [
        ("training_id", "training_master", "training_id", "training_name", "training_name", False),
    ],
    "success_story": [
        ("department_id", "department_master", "department_id", "department_name", "departments", True),
    ],
}


def _find_accessible_record(
    db: Session, supervisor_id: int, record_type: str, record_id: int
) -> dict[str, Any] | None:
    if record_type not in TABLE_PK_MAP:
        return None
    pk_col = TABLE_PK_MAP[record_type]
    code_col = TABLE_CODE_MAP[record_type]
    ent_type = _VERIF_ENTITY_TYPE_MAP[record_type]
    row = db.execute(
        text(
            f"""
            SELECT r.{pk_col} AS record_id, r.{code_col} AS record_code,
                   r.volunteer_id, r.verification_status,
                   v.state_lgd_code, st.state_name,
                   v.district_lgd_code, d.district_name
            FROM public.{record_type} r
            JOIN public.volunteer_registration v ON v.volunteer_id = r.volunteer_id
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            WHERE r.{pk_col} = :rid
              AND (
                  v.supervisor_id = :me
                  OR EXISTS (
                      SELECT 1 FROM public.record_verification_log l
                      WHERE l.entity_type = :etype
                        AND l.entity_id = r.{pk_col}
                        AND l.target_supervisor_id = :me
                  )
              )
            """
        ),
        {"rid": record_id, "me": supervisor_id, "etype": ent_type},
    ).mappings().one_or_none()
    return dict(row) if row else None


def get_verification_detail(
    db: Session,
    *,
    supervisor_id: int,
    record_type: str,
    record_id: int,
) -> dict[str, Any] | None:
    """Full volunteer-entered detail for one field record, accessible to own team or escalated recipient."""
    if not _find_accessible_record(db, supervisor_id, record_type, record_id):
        return None

    pk_col = TABLE_PK_MAP[record_type]
    code_col = TABLE_CODE_MAP[record_type]

    row = db.execute(
        text(f"SELECT * FROM public.{record_type} WHERE {pk_col} = :rid"),
        {"rid": record_id},
    ).mappings().one_or_none()
    if row is None:
        return None
    team_ids = get_team_volunteer_ids(db, supervisor_id)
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

    # success_story departments fallback via join table if department_id array is empty
    if record_type == "success_story" and not detail.get("departments"):
        dept_names = db.execute(
            text(
                """
                SELECT dm.department_name
                FROM public.success_story_department ssd
                JOIN public.department_master dm ON dm.department_id = ssd.department_id
                WHERE ssd.story_id = :sid
                ORDER BY dm.sort_order, dm.department_name
                """
            ),
            {"sid": record_id},
        ).scalars().all()
        if dept_names:
            detail["departments"] = list(dept_names)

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
    rec = _find_accessible_record(db, supervisor_id, record_type, record_id)
    if not rec:
        return None
    return {
        "record_id": rec["record_id"],
        "record_code": rec["record_code"],
        "verification_status": rec["verification_status"],
    }


def get_verification_escalation_targets(
    db: Session, supervisor_id: int, record_type: str, record_id: int
) -> dict[str, Any] | None:
    rec = _find_accessible_record(db, supervisor_id, record_type, record_id)
    if not rec:
        return None
    sender_dept_id, sender_dept_name, depts, district_nodal, state_nodal = _build_geo_escalation_targets(
        db, supervisor_id, rec["state_lgd_code"], rec["district_lgd_code"]
    )
    return {
        "record_type": record_type,
        "record_id": rec["record_id"],
        "record_code": rec["record_code"],
        "state_lgd_code": rec["state_lgd_code"],
        "state_name": rec["state_name"],
        "district_lgd_code": rec["district_lgd_code"],
        "district_name": rec["district_name"],
        "sender_department_id": sender_dept_id,
        "sender_department_name": sender_dept_name,
        "departments": depts,
        "district_nodal": district_nodal,
        "state_nodal": state_nodal,
    }


def get_verification_history(
    db: Session, supervisor_id: int, record_type: str, record_id: int
) -> list[dict[str, Any]] | None:
    if not _find_accessible_record(db, supervisor_id, record_type, record_id):
        return None
    ent_type = _VERIF_ENTITY_TYPE_MAP[record_type]
    rows = db.execute(
        text(
            """
            SELECT l.verification_log_id, l.from_status, l.to_status, l.escalation_type,
                   l.remarks, l.changed_at,
                   fsup.supervisor_name,
                   COALESCE(fdm.department_name, fsup.department_name) AS supervisor_department,
                   tdm.department_name AS target_department_name,
                   tsup.supervisor_name AS target_supervisor_name,
                   tadm.account_name AS target_admin_name
            FROM public.record_verification_log l
            LEFT JOIN public.cohv_supervisor fsup ON fsup.supervisor_id = l.supervisor_id
            LEFT JOIN public.department_master fdm ON fdm.department_id = fsup.department_id
            LEFT JOIN public.department_master tdm ON tdm.department_id = l.target_department_id
            LEFT JOIN public.cohv_supervisor tsup ON tsup.supervisor_id = l.target_supervisor_id
            LEFT JOIN public.master_admin_account tadm ON tadm.admin_id = l.target_admin_id
            WHERE l.entity_type = :etype AND l.entity_id = :eid
            ORDER BY l.changed_at DESC, l.verification_log_id DESC
            """
        ),
        {"etype": ent_type, "eid": record_id},
    ).mappings().all()
    return [dict(r) for r in rows]


def mark_received_verifications_seen(db: Session, supervisor_id: int) -> int:
    result = db.execute(
        text(
            """
            UPDATE public.record_verification_log
               SET seen_at = CURRENT_TIMESTAMP
             WHERE target_supervisor_id = :me
               AND seen_at IS NULL
            """
        ),
        {"me": supervisor_id},
    )
    db.commit()
    return result.rowcount or 0


def _create_volunteer_notification(
    db: Session, volunteer_id: int, title: str, detail: str
) -> None:
    db.execute(
        text(
            """
            INSERT INTO public.notification (volunteer_id, title, detail)
            VALUES (:vid, :title, :detail)
            """
        ),
        {"vid": volunteer_id, "title": title[:150], "detail": detail},
    )


def set_verification_status(
    db: Session,
    *,
    supervisor_id: int,
    record_type: str,
    record_id: int,
    new_status: str,
    remarks: str | None = None,
    escalation_type: str | None = None,
    department_ids: list[int] | None = None,
    target_supervisor_id: int | None = None,
) -> dict[str, Any] | None:
    rec = _find_accessible_record(db, supervisor_id, record_type, record_id)
    if not rec:
        return None

    clean_remarks = (remarks or "").strip() or None
    if new_status == "RETURNED" and not clean_remarks:
        raise ValueError("Please provide remarks explaining what the volunteer needs to correct.")
    if new_status == "ESCALATED" and not clean_remarks:
        raise ValueError("Please provide remarks explaining why this report is being escalated.")

    pk_col = TABLE_PK_MAP[record_type]
    code_col = TABLE_CODE_MAP[record_type]
    ent_type = _VERIF_ENTITY_TYPE_MAP[record_type]
    from_status = rec["verification_status"]

    sup_row = db.execute(
        text("SELECT supervisor_name FROM public.cohv_supervisor WHERE supervisor_id = :me"),
        {"me": supervisor_id},
    ).mappings().one_or_none()
    sup_name = sup_row["supervisor_name"] if sup_row else "Supervisor"

    entries: list[dict[str, Any]] = []
    target_labels: list[str] = []

    if new_status == "ESCALATED":
        esc_type = escalation_type or "INTER_DEPARTMENT"
        state_code = rec["state_lgd_code"]
        district_code = rec["district_lgd_code"]

        if esc_type == "INTER_DEPARTMENT":
            chosen_ids = list(dict.fromkeys(department_ids or []))
            if not chosen_ids:
                raise ValueError("Please select at least one department to escalate this report to.")
            sender_dept_id, _ = _get_supervisor_department(db, supervisor_id)
            dept_rows = db.execute(
                text(
                    """
                    SELECT department_id, department_name
                    FROM public.department_master
                    WHERE is_active = TRUE AND department_id = ANY(:ids)
                    """
                ),
                {"ids": chosen_ids},
            ).mappings().all()
            valid_depts = {r["department_id"]: r["department_name"] for r in dept_rows}
            non_self_ids = [did for did in chosen_ids if did in valid_depts and did != sender_dept_id]
            if not non_self_ids:
                raise ValueError("Choose a different active department for inter-departmental escalation.")
            for did in non_self_ids:
                dname = valid_depts[did]
                if target_supervisor_id is not None and len(non_self_ids) == 1:
                    chosen_sup = _resolve_single_supervisor_target(
                        db,
                        supervisor_id=supervisor_id,
                        state_code=state_code,
                        district_code=district_code,
                        dept_id=did,
                        target_supervisor_id=target_supervisor_id,
                    )
                    target_labels.append(f"{chosen_sup['supervisor_name']} ({dname})")
                    entries.append({
                        "escalation_type": esc_type,
                        "target_supervisor_id": chosen_sup["supervisor_id"],
                        "target_department_id": did,
                        "target_admin_id": None,
                    })
                    continue
                target_labels.append(dname)
                sups = []
                if state_code is not None and district_code is not None:
                    sups = db.execute(
                        text(
                            """
                            SELECT supervisor_id FROM public.cohv_supervisor
                            WHERE is_active = TRUE
                              AND state_lgd_code = :st
                              AND district_lgd_code = :dt
                              AND department_id = :did
                              AND supervisor_id <> :me
                            """
                        ),
                        {"st": state_code, "dt": district_code, "did": did, "me": supervisor_id},
                    ).scalars().all()
                if sups:
                    for sid in sups:
                        entries.append({
                            "escalation_type": esc_type,
                            "target_supervisor_id": sid,
                            "target_department_id": did,
                            "target_admin_id": None,
                        })
                else:
                    entries.append({
                        "escalation_type": esc_type,
                        "target_supervisor_id": None,
                        "target_department_id": did,
                        "target_admin_id": None,
                    })
        elif esc_type == "DISTRICT_NODAL":
            admins = []
            if district_code is not None:
                admins = db.execute(
                    text(
                        """
                        SELECT a.admin_id, a.account_name
                        FROM public.master_admin_account a
                        JOIN public.role_master r ON r.role_id = a.role_id
                        WHERE a.is_active = TRUE AND r.is_active = TRUE
                          AND r.role_code = 'DISTRICT_ADMIN'
                          AND a.district_lgd_code = :dt
                          AND (a.state_lgd_code IS NULL OR :st IS NULL OR a.state_lgd_code = :st)
                        """
                    ),
                    {"dt": district_code, "st": state_code},
                ).mappings().all()
            target_labels.append(f"District Nodal ({rec['district_name'] or 'district'})")
            if admins:
                for adm in admins:
                    entries.append({
                        "escalation_type": esc_type,
                        "target_supervisor_id": None,
                        "target_department_id": None,
                        "target_admin_id": adm["admin_id"],
                    })
            else:
                entries.append({
                    "escalation_type": esc_type,
                    "target_supervisor_id": None,
                    "target_department_id": None,
                    "target_admin_id": None,
                })
        elif esc_type == "STATE_NODAL":
            admins = []
            if state_code is not None:
                admins = db.execute(
                    text(
                        """
                        SELECT a.admin_id, a.account_name
                        FROM public.master_admin_account a
                        JOIN public.role_master r ON r.role_id = a.role_id
                        WHERE a.is_active = TRUE AND r.is_active = TRUE
                          AND r.role_code = 'STATE_ADMIN'
                          AND a.state_lgd_code = :st
                        """
                    ),
                    {"st": state_code},
                ).mappings().all()
            target_labels.append(f"State Nodal ({rec['state_name'] or 'state'})")
            if admins:
                for adm in admins:
                    entries.append({
                        "escalation_type": esc_type,
                        "target_supervisor_id": None,
                        "target_department_id": None,
                        "target_admin_id": adm["admin_id"],
                    })
            else:
                entries.append({
                    "escalation_type": esc_type,
                    "target_supervisor_id": None,
                    "target_department_id": None,
                    "target_admin_id": None,
                })
        else:
            raise ValueError("Unsupported escalation type.")
    else:
        entries.append({
            "escalation_type": None,
            "target_supervisor_id": None,
            "target_department_id": None,
            "target_admin_id": None,
        })

    row = db.execute(
        text(
            f"""
            UPDATE public.{record_type}
               SET verification_status = :status,
                   updated_at = CURRENT_TIMESTAMP
             WHERE {pk_col} = :rid
            RETURNING {pk_col} AS record_id, {code_col} AS record_code, verification_status
            """
        ),
        {"status": new_status, "rid": record_id},
    ).mappings().one()

    for entry in entries:
        db.execute(
            text(
                """
                INSERT INTO public.record_verification_log
                    (entity_type, entity_id, from_status, to_status, supervisor_id,
                     escalation_type, target_supervisor_id, target_department_id, target_admin_id, remarks)
                VALUES
                    (:etype, :eid, :from_status, :to_status, :me,
                     :esc_type, :target_sup, :target_dept, :target_admin, :remarks)
                """
            ),
            {
                "etype": ent_type,
                "eid": record_id,
                "from_status": from_status,
                "to_status": new_status,
                "me": supervisor_id,
                "esc_type": entry["escalation_type"],
                "target_sup": entry["target_supervisor_id"],
                "target_dept": entry["target_department_id"],
                "target_admin": entry["target_admin_id"],
                "remarks": clean_remarks,
            },
        )

    code = row["record_code"]
    notif_map = {
        "UNDER_REVIEW": ("Report under review", f"Your report {code} is under review by {sup_name}."),
        "VERIFIED": ("Report verified", f"Your report {code} has been verified by {sup_name}."),
        "RETURNED": ("Correction required", f"Your report {code} was returned for correction: {clean_remarks}"),
        "ESCALATED": (
            "Report escalated",
            f"Your report {code} was escalated to {', '.join(target_labels) or 'higher authority'} for review. Remarks: {clean_remarks}",
        ),
        "CLOSED": ("Report closed", f"Your report {code} has been closed by {sup_name}."),
    }
    title, detail = notif_map.get(new_status, ("Report status updated", f"Your report {code} status changed to {new_status}."))
    _create_volunteer_notification(db, rec["volunteer_id"], title, detail)

    db.commit()
    result = {
        **dict(row),
        "record_type": record_type,
        "escalations_created": len(entries) if new_status == "ESCALATED" else 0,
    }
    if new_status == "ESCALATED" and target_labels:
        result["summary_message"] = f"Report {code} escalated to {', '.join(target_labels)}."
    return result
