from typing import Annotated

from fastapi import APIRouter, Depends, Path, Request, status
from sqlalchemy.orm import Session

from app.common.attachments import parse_multipart_or_json
from app.database.session import get_db
from app.auth.dependencies import get_current_volunteer_id, get_current_actor
from app.cohv_module.awareness import service
from app.cohv_module.awareness.schemas import (
    AwarenessActivityCreate,
    AwarenessActivityUpdate,
    AwarenessActivityResponse,
    AwarenessAllResponse,   
    AwarenessSingleResponse,
    AwarenessListQuery,
    AwarenessListResponse,
)

router = APIRouter(prefix="/api/awareness-activities", tags=["Awareness Activities"])


@router.get("", response_model=AwarenessListResponse, status_code=status.HTTP_200_OK)
def list_awareness_activities(
    query: AwarenessListQuery = Depends(),
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Return the authenticated volunteer's paginated awareness activities."""
    return service.list_activities(db, volunteer_id, query)


@router.get("/all", response_model=AwarenessAllResponse, status_code=status.HTTP_200_OK)
def list_all_awareness_activities(
    volunteer_id: int | None = None,
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    supervisor_id = actor.get("supervisor_id") if actor else None
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_activities(db, v_id, supervisor_id=supervisor_id),
    }


@router.get(
    "/{awareness_id}",
    response_model=AwarenessSingleResponse,
    status_code=status.HTTP_200_OK,
)
def get_awareness_activity(
    awareness_id: int = Path(
        ...,
        gt=0,
        le=2147483647,
        description="The awareness activity ID to retrieve. Must be a positive integer greater than zero.",
    ),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Retrieve a single awareness activity by ID with server-side validation and authorization."""
    record = service.get_activity_by_id(
        db=db,
        awareness_id=awareness_id,
        volunteer_id=actor.get("volunteer_id"),
        supervisor_id=actor.get("supervisor_id"),
    )
    return {
        "success": True,
        "message": "Awareness activity fetched successfully",
        "data": record,
    }


@router.post("", response_model=AwarenessActivityResponse, status_code=status.HTTP_201_CREATED)
async def create_awareness_activity(
    request: Request,
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    data = await parse_multipart_or_json(request, AwarenessActivityCreate)
    return service.create_activity(db, volunteer_id, data)


@router.put(
    "/{awareness_id}",
    response_model=AwarenessSingleResponse,
    status_code=status.HTTP_200_OK,
    summary="Update awareness activity",
)
async def update_awareness_activity(
    request: Request,
    awareness_id: Annotated[
        int,
        Path(
            gt=0,
            le=2147483647,
            description="The awareness activity ID to update. Must be a positive integer greater than zero.",
        ),
    ],
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Update an awareness activity with role-based authority and input validation.
    - COHV: can update their own awareness activity before verification/closure.
    - SUPERVISOR: can update awareness activities within their assigned jurisdiction.
    """
    data = await parse_multipart_or_json(request, AwarenessActivityUpdate)
    updated = service.update_activity(
        db=db,
        awareness_id=awareness_id,
        data=data,
        actor=actor,
    )
    return {
        "success": True,
        "message": "Awareness activity updated successfully",
        "data": updated,
    }
