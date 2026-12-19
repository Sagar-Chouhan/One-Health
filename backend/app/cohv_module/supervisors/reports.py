"""Supervisor scope adapter for the shared COHV report builder."""
from typing import Any
from sqlalchemy.orm import Session
from app.common.reporting import REPORT_TYPES, build_scoped_report
from app.cohv_module.supervisors.repository import find_by_id, get_team_volunteer_ids

def build_report(db: Session, *, supervisor_id: int, report_type: str,
                 from_date: str | None, to_date: str | None) -> dict[str, Any]:
    """Build a single module report: volunteer block + module records."""
    sup = find_by_id(db, supervisor_id) or {}
    ids = get_team_volunteer_ids(db, supervisor_id)

    supervisor = {
        "name": sup.get("supervisor_name") or "Supervisor",
        "code": sup.get("supervisor_code") or "",
        "designation": sup.get("designation") or "",
        "department": sup.get("department_name") or "",
        "block": sup.get("block_name") or "",
        "district": sup.get("district_name") or "",
        "state": sup.get("state_name") or "",
    }

    return build_scoped_report(db, ids=ids, supervisor=supervisor, report_type=report_type,
                               from_date=from_date, to_date=to_date)
