from fastapi import APIRouter, Depends, Path, Request, status
from sqlalchemy.orm import Session

from app.common.attachments import parse_multipart_or_json
from app.database.session import get_db
from app.auth.dependencies import get_current_volunteer_id, get_current_actor, get_optional_actor
from app.cohv_module.success_stories import service
from app.cohv_module.success_stories.schemas import (
    SuccessStoryCreate,
    SuccessStoryUpdate,
    SuccessStoryResponse,
    SuccessStoryAllResponse,
    SuccessStorySingleResponse,
)

router = APIRouter(
    prefix="/api/success-stories",
    tags=["Success Stories"],
)


@router.get("/all", response_model=SuccessStoryAllResponse, status_code=status.HTTP_200_OK)
def list_all_success_stories(
    volunteer_id: int | None = None,
    actor: dict | None = Depends(get_optional_actor),
    db: Session = Depends(get_db),
):
    """Retrieve all success stories."""
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    supervisor_id = actor.get("supervisor_id") if actor else None
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_stories(db, v_id, supervisor_id=supervisor_id),
    }


@router.get(
    "/{story_id}",
    response_model=SuccessStorySingleResponse,
    status_code=status.HTTP_200_OK,
)
def success_story_details(
    story_id: int = Path(
        ...,
        gt=0,
        le=2147483647,
        description="The success story ID to retrieve. Must be a positive integer greater than zero.",
    ),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Retrieve a single success story by ID with server-side validation and authorization."""
    record = service.get_story(
        db=db,
        story_id=story_id,
        volunteer_id=actor.get("volunteer_id"),
        supervisor_id=actor.get("supervisor_id"),
    )
    return {
        "success": True,
        "message": "Success story record fetched successfully",
        "data": record,
    }


@router.post(
    "",
    response_model=SuccessStoryResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_success_story(
    request: Request,
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    data = await parse_multipart_or_json(request, SuccessStoryCreate)
    data.volunteer_id = volunteer_id
    return service.create_story(db, volunteer_id, data)


@router.put(
    "/{story_id}",
    response_model=SuccessStorySingleResponse,
    status_code=status.HTTP_200_OK,
    summary="Update success story record",
)
async def update_success_story(
    request: Request,
    story_id: int = Path(
        ...,
        gt=0,
        le=2147483647,
        description="The success story ID to update. Must be a positive integer greater than zero.",
    ),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Update a success story record with role-based authority and input validation.
    - COHV: can update their own success stories before verification/closure.
    - SUPERVISOR: can update success stories within their jurisdiction.
    """
    data = await parse_multipart_or_json(request, SuccessStoryUpdate)
    updated = service.update_story(
        db=db,
        story_id=story_id,
        data=data,
        actor=actor,
    )
    return {
        "success": True,
        "message": "Success story record updated successfully",
        "data": updated,
    }
