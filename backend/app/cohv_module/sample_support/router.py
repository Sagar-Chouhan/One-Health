from fastapi import APIRouter, Depends, Path, Request, status
from sqlalchemy.orm import Session

from app.common.attachments import parse_multipart_or_json
from app.database.session import get_db
from app.auth.dependencies import get_current_volunteer_id, get_current_actor
from app.cohv_module.sample_support import service
from app.cohv_module.sample_support.schemas import (
    SampleSupportCreate,
    SampleSupportUpdate,
    SampleSupportResponse,
    SampleSupportAllResponse,
    SampleSupportSingleResponse,
)

router = APIRouter(prefix="/api/sample-support", tags=["Sample Support"])


@router.get("/all", response_model=SampleSupportAllResponse, status_code=status.HTTP_200_OK)
@router.get("", response_model=SampleSupportAllResponse, status_code=status.HTTP_200_OK, include_in_schema=False)
def list_all_sample_support(
    volunteer_id: int | None = None,
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Retrieve all sample support records."""
    v_id = volunteer_id
    if actor and actor.get("role") == "COHV":
        v_id = actor.get("volunteer_id")
    supervisor_id = actor.get("supervisor_id") if actor else None
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": service.list_all_samples(db, v_id, supervisor_id=supervisor_id),
    }


@router.get(
    "/{sample_id}",
    response_model=SampleSupportSingleResponse,
    status_code=status.HTTP_200_OK,
)
def sample_support_details(
    sample_id: int = Path(
        ...,
        gt=0,
        le=2147483647,
        description="The sample support ID to retrieve. Must be a positive integer greater than zero.",
    ),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Retrieve a single sample support record by ID with server-side validation and authorization."""
    record = service.get_sample(
        db=db,
        sample_id=sample_id,
        volunteer_id=actor.get("volunteer_id"),
        supervisor_id=actor.get("supervisor_id"),
    )
    return {
        "success": True,
        "message": "Sample support record fetched successfully",
        "data": record,
    }


@router.post("", response_model=SampleSupportResponse, status_code=status.HTTP_201_CREATED)
async def create_sample_support(
    request: Request,
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    data = await parse_multipart_or_json(request, SampleSupportCreate)
    data.volunteer_id = volunteer_id
    return service.create_sample(db, volunteer_id, data)


@router.put(
    "/{sample_id}",
    response_model=SampleSupportSingleResponse,
    status_code=status.HTTP_200_OK,
    summary="Update sample support record",
)
async def update_sample_support(
    request: Request,
    sample_id: int = Path(
        ...,
        gt=0,
        le=2147483647,
        description="The sample support ID to update. Must be a positive integer greater than zero.",
    ),
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Update a sample support record with role-based authority and input validation.
    - COHV: can update their own sample support records before verification/closure.
    - SUPERVISOR: can update sample support records within their jurisdiction.
    """
    data = await parse_multipart_or_json(request, SampleSupportUpdate)
    updated = service.update_sample(
        db=db,
        sample_id=sample_id,
        data=data,
        actor=actor,
    )
    return {
        "success": True,
        "message": "Sample support record updated successfully",
        "data": updated,
    }
