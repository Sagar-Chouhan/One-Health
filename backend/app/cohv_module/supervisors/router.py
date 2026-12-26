import logging
from datetime import date

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Path, Query, status
from sqlalchemy.orm import Session

from app.common import alert_mailer
from app.database.session import get_db
from app.master_module.departments import repository as departments
from app.master_module.departments.schemas import DepartmentName
from app.cohv_module.supervisors import repository, reports, service
from app.cohv_module.supervisors.dependencies import get_current_supervisor_id
from app.cohv_module.supervisors.schemas import (
    RegistrationActionRequest,
    RegistrationActionResponse,
    RegistrationRow,
    TeamMember,
    SupervisorLocationOption,
    SupervisorLoginRequest,
    SupervisorLoginResponse,
    SupervisorOption,
    TeamSummary,
    AlertActionRequest,
    AlertActionResponse,
    AlertEscalationHistoryItem,
    AlertEscalationTargetsResponse,
    AlertRow,
    VerificationActionRequest,
    VerificationActionResponse,
    VerificationEscalationTargetsResponse,
    VerificationHistoryItem,
    VerificationRow,
)
router = APIRouter(
    prefix="/api/supervisors",
    tags=["Supervisors"],
)


@router.get("/by-location", response_model=list[SupervisorLocationOption])
def get_supervisors_by_location(
    state_lgd_code: int = Query(gt=0),
    district_lgd_code: int = Query(gt=0),
    block_lgd_code: int | None = Query(default=None, gt=0),
    db: Session = Depends(get_db),
):
    """Web sign-in: supervisors in the chosen State > District > Block."""
    return repository.by_location(
        db,
        state_lgd_code=state_lgd_code,
        district_lgd_code=district_lgd_code,
        block_lgd_code=block_lgd_code,
    )


@router.post("/login", response_model=SupervisorLoginResponse)
def supervisor_login(data: SupervisorLoginRequest, db: Session = Depends(get_db)):
    """Sign a COHV supervisor in with e-mail and password."""
    return service.login(db, data)


# ---- signed-in supervisor's own team (dashboard + approvals) ----------------

@router.get("/me")
def my_profile(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """The signed-in supervisor's profile information with administrative jurisdiction."""
    sup = repository.find_by_id(db, supervisor_id)
    if not sup:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Supervisor profile not found.")
    return sup


@router.get("/me/summary", response_model=TeamSummary)
def my_team_summary(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
    from_date: date | None = None,
    to_date: date | None = None,
):
    """Dashboard counts for the signed-in supervisor's team."""
    if from_date and to_date and from_date > to_date:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "From date cannot be after To date.")
    return repository.team_summary(db, supervisor_id, from_date=from_date, to_date=to_date)


@router.get("/me/team", response_model=list[TeamMember])
def my_team(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """The supervisor's team with each volunteer's activity breakdown, for the
    dashboard's 'Where your team works' list and map."""
    return repository.team_members(db, supervisor_id)


@router.get("/me/registrations", response_model=list[RegistrationRow])
def my_team_registrations(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Volunteers reporting to the signed-in supervisor, for the Approvals queue."""
    return repository.team_registrations(db, supervisor_id)


@router.post(
    "/me/registrations/{volunteer_id}/action",
    response_model=RegistrationActionResponse,
)
def act_on_registration(
    data: RegistrationActionRequest,
    volunteer_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Approve, reject, deactivate, suspend or reinstate a volunteer on your team."""
    new_status = repository.STATUS_FOR_ACTION[data.action]
    row = repository.set_volunteer_status(
        db,
        supervisor_id=supervisor_id,
        volunteer_id=volunteer_id,
        new_status=new_status,
        remarks=data.remarks,
    )
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Volunteer not found on your team.")
    done = {"approve": "approved and activated", "reject": "rejected",
            "deactivate": "deactivated", "suspend": "suspended", "reinstate": "reinstated"}
    return {"message": f"Volunteer {done[data.action]}.", **row}


LEGACY_COHV_MAP = {
    "Public Health": "Public Health Department",
    "Animal": "Animal Husbandry Department",
    "Animal Department": "Animal Husbandry Department",
    "Animal Husbandry Department": "Animal Husbandry Department",
    "Wildlife": "Wildlife Department",
    "Environment": "Environment Department",
}


@router.get("", response_model=list[SupervisorOption])
def get_supervisors(
    department_id: int | None = Query(
        default=None,
        description="Select active department by ID",
        examples=[1],
    ),
    department_name: str | None = Query(
        default=None,
        description="Select active department by name (legacy/fallback)",
    ),
    cohv_type: str | None = Query(
        default=None,
        description="Legacy parameter for department name",
        include_in_schema=False,
    ),
    state_lgd_code: int = Query(gt=0, description="State LGD code", examples=[36]),
    district_lgd_code: int = Query(gt=0, description="District LGD code", examples=[694]),
    db: Session = Depends(get_db),
):
    dept_id = department_id
    dept_name = None

    if dept_id is not None:
        dept = departments.get_active_department(db, dept_id)
        if dept is None:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                "Department is invalid or inactive.",
            )
        dept_name = dept["department_name"]
    else:
        raw_dept = (
            department_name.value if hasattr(department_name, "value") else str(department_name)
        ) if department_name is not None else cohv_type

        if not raw_dept:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_ENTITY,
                "department_id is required.",
            )

        dept_value = LEGACY_COHV_MAP.get(str(raw_dept).strip(), str(raw_dept).strip())
        dept = departments.get_active_department_by_name(db, dept_value)
        if dept is None:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_ENTITY,
                "Department name must be an active department.",
            )
        dept_id = dept["department_id"]
        dept_name = dept["department_name"]

    return repository.list_for(
        db,
        department_id=dept_id,
        department_name=dept_name,
        state_lgd_code=state_lgd_code,
        district_lgd_code=district_lgd_code,
    )


@router.get("/me/reports/{report_type}")
def my_module_report(
    report_type: str = Path(
        description="One of: event, referral, awareness, sample, "
        "training_imparted, training_attended, success_story, monthly_summary",
    ),
    from_date: str | None = Query(default=None, description="Range start (YYYY-MM-DD)"),
    to_date: str | None = Query(default=None, description="Range end (YYYY-MM-DD)"),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Per-module COHV report for the signed-in supervisor's team.

    Returns the 'Volunteer and reporting period' block (all team volunteers,
    as registered) plus the chosen module's records for the date range. The
    frontend renders this as a PDF (green header) or Excel export.
    """
    if report_type not in reports.REPORT_TYPES:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            f"Invalid report type '{report_type}'. Supported: {', '.join(reports.REPORT_TYPES)}",
        )
    return reports.build_report(
        db,
        supervisor_id=supervisor_id,
        report_type=report_type,
        from_date=from_date,
        to_date=to_date,
    )


@router.get("/me/alerts", response_model=list[AlertRow])
def my_team_alerts(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Alerts escalations queue for the signed-in supervisor's team."""
    return repository.team_alerts(db, supervisor_id)


@router.post("/me/alerts/mark-seen")
def mark_alerts_seen(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Mark all received escalated alerts as seen for the signed-in supervisor."""
    updated = repository.mark_received_alerts_seen(db, supervisor_id)
    return {"marked_seen": updated}


@router.get("/me/alerts/{alert_id}/targets", response_model=AlertEscalationTargetsResponse)
def alert_escalation_targets(
    alert_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Eligible inter-department supervisors (same state & district), District Nodal, and State Nodal."""
    data = repository.get_alert_escalation_targets(db, supervisor_id, alert_id)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Alert not found in your queue.")
    return data


@router.get("/me/alerts/{alert_id}/history", response_model=list[AlertEscalationHistoryItem])
def alert_escalation_history(
    alert_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Escalation timeline for an alert in the supervisor's queue."""
    rows = repository.get_alert_escalation_history(db, supervisor_id, alert_id)
    if rows is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Alert not found in your queue.")
    return rows


@router.post(
    "/me/alerts/{alert_id}/action",
    response_model=AlertActionResponse,
)
def act_on_alert(
    data: AlertActionRequest,
    background_tasks: BackgroundTasks,
    alert_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Escalate (inter-department, district nodal, state nodal), resolve, or close an alert."""
    dept_ids = list(data.department_ids or [])
    if data.department_id and data.department_id not in dept_ids:
        dept_ids.append(data.department_id)
    try:
        row = repository.set_alert_status(
            db,
            supervisor_id=supervisor_id,
            alert_id=alert_id,
            action=data.action,
            remarks=data.remarks,
            escalation_type=data.escalation_type,
            department_ids=dept_ids or None,
            department_name=data.department,
            target_supervisor_id=data.target_supervisor_id,
        )
    except ValueError as exc:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, str(exc)) from exc
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Alert not found in your queue.")
    message = row.pop("summary_message", None) or f"Alert {data.action} completed."
    email_targets = row.pop("email_targets", None)
    if email_targets:
        try:
            payloads = alert_mailer.prepare_escalation_emails(
                db,
                alert_id=row["alert_id"],
                from_supervisor_id=supervisor_id,
                escalation_type=email_targets["escalation_type"],
                target_supervisor_ids=email_targets.get("target_supervisor_ids"),
                target_admin_ids=email_targets.get("target_admin_ids"),
                remarks=email_targets.get("remarks"),
            )
            if payloads:
                background_tasks.add_task(alert_mailer.dispatch_alert_emails, payloads)
        except Exception as mail_exc:  # noqa: BLE001 - never fail committed escalation
            logging.getLogger(__name__).warning(
                "Failed to prepare escalation email for alert %s: %s", alert_id, mail_exc
            )
    return {"message": message, **row}


@router.get("/me/verifications", response_model=list[VerificationRow])
def my_team_verifications(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Field-records awaiting verification queue for the signed-in supervisor's team."""
    return repository.team_verifications(db, supervisor_id)


@router.post("/me/verifications/mark-seen")
def mark_verifications_seen(
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Mark all received escalated verification records as seen."""
    updated = repository.mark_received_verifications_seen(db, supervisor_id)
    return {"marked_seen": updated}


@router.get("/me/verifications/{record_type}/{record_id}/targets", response_model=VerificationEscalationTargetsResponse)
def verification_escalation_targets(
    record_type: str = Path(),
    record_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Eligible inter-department supervisors (same state & district), District Nodal, and State Nodal."""
    if record_type not in repository.TABLE_PK_MAP:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Invalid record type '{record_type}'.")
    data = repository.get_verification_escalation_targets(db, supervisor_id, record_type, record_id)
    if data is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Record not found in your queue.")
    return data


@router.get("/me/verifications/{record_type}/{record_id}/history", response_model=list[VerificationHistoryItem])
def verification_history(
    record_type: str = Path(),
    record_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Audit and escalation history for a field record."""
    if record_type not in repository.TABLE_PK_MAP:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Invalid record type '{record_type}'.")
    rows = repository.get_verification_history(db, supervisor_id, record_type, record_id)
    if rows is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Record not found in your queue.")
    return rows


@router.get("/me/verifications/{record_type}/{record_id}")
def my_team_verification_detail(
    record_type: str = Path(),
    record_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Full volunteer-entered detail for a single field record (all fields the
    volunteer filled, with lookup ids resolved to names + attachments)."""
    if record_type not in repository.TABLE_PK_MAP:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            f"Invalid record type '{record_type}'. Supported: {', '.join(repository.TABLE_PK_MAP.keys())}",
        )
    detail = repository.get_verification_detail(
        db, supervisor_id=supervisor_id, record_type=record_type, record_id=record_id
    )
    if detail is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Record not found on your team.")
    return detail


STATUS_ACTION_MAP = {
    "under_review": ("UNDER_REVIEW", "Under Review"),
    "under review": ("UNDER_REVIEW", "Under Review"),
    "verified": ("VERIFIED", "Verified"),
    "verify": ("VERIFIED", "Verified"),
    "returned": ("RETURNED", "Returned for Correction"),
    "returned for correction": ("RETURNED", "Returned for Correction"),
    "returned_for_correction": ("RETURNED", "Returned for Correction"),
    "reject": ("RETURNED", "Returned for Correction"),
    "rejected": ("RETURNED", "Returned for Correction"),
    "escalated": ("ESCALATED", "Escalated"),
    "escalate": ("ESCALATED", "Escalated"),
    "closed": ("CLOSED", "Closed"),
    "close": ("CLOSED", "Closed"),
    "submitted": ("SUBMITTED", "Submitted"),
}


@router.post(
    "/me/verifications/{record_type}/{record_id}/action",
    response_model=VerificationActionResponse,
)
def act_on_verification(
    data: VerificationActionRequest,
    record_type: str = Path(),
    record_id: int = Path(gt=0),
    supervisor_id: int = Depends(get_current_supervisor_id),
    db: Session = Depends(get_db),
):
    """Change verification state for a field record with strict validation."""
    # 1. Validate record_type
    if record_type not in repository.TABLE_PK_MAP:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            f"Invalid record type '{record_type}'. Supported: {', '.join(repository.TABLE_PK_MAP.keys())}"
        )

    # 2. Validate action status
    raw_action = data.action.strip().lower()
    if raw_action not in STATUS_ACTION_MAP:
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            f"Invalid status '{data.action}'. Allowed: Under Review, Verified, Returned for Correction, Escalated, Closed."
        )

    canonical_status, display_label = STATUS_ACTION_MAP[raw_action]

    # 3. Check existing record
    existing = repository.get_current_record_status(
        db, supervisor_id=supervisor_id, record_type=record_type, record_id=record_id
    )
    if existing is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Record not found on your team.")

    if existing["verification_status"] == canonical_status and canonical_status != "ESCALATED":
        return {
            "message": f"Record {existing['record_code']} is already in '{display_label}' status.",
            "record_id": record_id,
            "record_code": existing["record_code"],
            "record_type": record_type,
            "verification_status": canonical_status,
            "escalations_created": 0,
        }

    # 4. Perform update + audit log + volunteer notification
    dept_ids = list(data.department_ids or [])
    if data.department_id and data.department_id not in dept_ids:
        dept_ids.append(data.department_id)
    try:
        row = repository.set_verification_status(
            db,
            supervisor_id=supervisor_id,
            record_type=record_type,
            record_id=record_id,
            new_status=canonical_status,
            remarks=data.remarks,
            escalation_type=data.escalation_type,
            department_ids=dept_ids or None,
            target_supervisor_id=data.target_supervisor_id,
        )
    except ValueError as exc:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, str(exc)) from exc
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Record not found in your queue.")

    message = row.pop("summary_message", None) or f"Record {row['record_code']} updated to '{display_label}'."
    return {
        "message": message,
        **row,
    }
