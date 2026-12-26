from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, Form, Path, Query, Request, status
from sqlalchemy.orm import Session

from app.common.attachments import parse_multipart_or_json
from app.database.session import get_db
from app.auth.dependencies import get_current_volunteer_id, get_current_actor, get_optional_actor
from app.cohv_module.events import service
from app.cohv_module.events.schemas import (
    EventFormMetadata,
    EventReportForm,
    EventReportUpdate,
    EventReportListItem,
    EventReportResponse,
    EventListQuery,
)

router = APIRouter(
    prefix="/api/events",
    tags=["Event Reporting"],
)


@router.get("/form-metadata", response_model=EventFormMetadata)
def form_metadata(
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Everything the Event Reporting form needs for the signed-in volunteer:
    the locked Primary sector (from their COHV type), its Event and Population
    dropdowns, their district's villages, and the attachment limits."""
    return service.get_form_metadata(db, volunteer_id)


@router.get("/all", response_model=dict, status_code=status.HTTP_200_OK)
def list_all_event_reports(
    volunteer_id: int | None = Query(default=None, description="Optional volunteer ID to filter records"),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """List all event reports.
    - If actor is a COHV volunteer: automatically filtered to that volunteer's records.
    - If volunteer_id is explicitly passed: filtered to that volunteer.
    - Supervisors only see reports from their assigned volunteers.
    """
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_event_reports(db, v_id, supervisor_id=actor.get("supervisor_id")),
    }


@router.get(
    "/{event_report_id}",
    response_model=dict,
    status_code=status.HTTP_200_OK,
)
def get_event_report_record(
    event_report_id: int = Path(
        ...,
        gt=0,
        le=2147483647,
        description="The event report ID to retrieve. Must be a positive integer greater than zero.",
    ),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Retrieve a single event report by ID with server-side validation and authorization."""
    record = service.get_event_report_by_id(
        db=db,
        event_report_id=event_report_id,
        volunteer_id=actor.get("volunteer_id"),
        supervisor_id=actor.get("supervisor_id"),
    )
    return {
        "success": True,
        "message": "Event report record fetched successfully",
        "data": record,
    }


@router.post(
    "",
    response_model=EventReportResponse,
    status_code=status.HTTP_201_CREATED,
)
async def submit_event_report(
    request: Request,
    background_tasks: BackgroundTasks,
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Submit an event report with its photos, videos and documents. The
    Primary sector is taken from the volunteer's COHV type, not the request."""
    data = await parse_multipart_or_json(request, EventReportForm)
    return service.create_event_report(db, volunteer_id, data, background_tasks=background_tasks)


@router.put(
    "/{event_report_id}",
    response_model=dict,
    status_code=status.HTTP_200_OK,
    summary="Update event report record",
)
async def update_event_report_record(
    request: Request,
    background_tasks: BackgroundTasks,
    event_report_id: Annotated[
        int,
        Path(
            gt=0,
            le=2147483647,
            description="The event report ID to update. Must be a positive integer greater than zero.",
        ),
    ],
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Update an existing event report record with server-side validation and authorization.
    - COHV: can update their own event report fields (cannot verify or close).
    - SUPERVISOR: can update event reports within their jurisdiction (including verification_status).
    """
    data = await parse_multipart_or_json(request, EventReportUpdate)
    updated = service.update_event_report(
        db=db,
        event_report_id=event_report_id,
        data=data,
        actor=actor,
        background_tasks=background_tasks,
    )
    return {
        "success": True,
        "message": "Event report record updated successfully",
        "data": updated,
    }
