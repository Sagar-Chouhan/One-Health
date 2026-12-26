from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Form, HTTPException, Path, Query, Request, status
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.common.attachments import parse_multipart_or_json
from app.database.session import get_db
from app.auth.dependencies import get_current_volunteer_id, get_current_actor, get_optional_actor
from app.cohv_module.referrals import service
from app.cohv_module.referrals.schema import (
    ReferralCreate,
    ReferralUpdate,
    ReferralResponse,
    ReferralAllResponse,
    ReferralSingleResponse,
)
from app.cohv_module.referrals.service import (
    create_referral,
    get_referral_by_id,
    update_referral,
)


router = APIRouter(
    prefix="/api/referrals",
    tags=["Referrals"],
)


@router.post(
    "",
    response_model=ReferralResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new referral",
)
async def post_referral(
    request: Request,
    actor: dict | None = Depends(get_optional_actor),
    db: Session = Depends(get_db),
):
    """Create a referral. JSON and multipart requests accept optional text
    `referral_institution_name` alongside the required `referral_facility_id`.
    """
    data = await parse_multipart_or_json(request, ReferralCreate)
    if actor:
        role = actor.get("role")
        if role == "COHV":
            # Authority check: volunteer cannot submit under someone else's ID
            if data.volunteer_id and data.volunteer_id != actor["volunteer_id"]:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "You cannot submit referrals on behalf of another volunteer.",
                    },
                )
            data.volunteer_id = actor["volunteer_id"]
        elif role == "SUPERVISOR":
            if data.volunteer_id:
                sup_check = db.execute(
                    text("SELECT supervisor_id FROM public.volunteer_registration WHERE volunteer_id = :v_id"),
                    {"v_id": data.volunteer_id},
                ).scalar_one_or_none()
                if sup_check != actor["supervisor_id"]:
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail={
                            "code": "FORBIDDEN",
                            "message": "You cannot submit referrals for a volunteer outside your jurisdiction.",
                        },
                    )
    return create_referral(
        db=db,
        data=data,
    )


@router.get(
    "/all",
    response_model=ReferralAllResponse,
    status_code=status.HTTP_200_OK,
    summary="List all referrals",
)
def list_all_referral_records(
    volunteer_id: Annotated[int | None, Query(gt=0, description="Optional volunteer ID to filter records")] = None,
    supervisor_id: Annotated[int | None, Query(gt=0, description="Optional supervisor ID to filter records")] = None,
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """List all referrals with role-based authority & validation.
    - COHV: can only view their own referrals.
    - SUPERVISOR: can only view referrals within their supervisor jurisdiction.
    - ADMIN: returns all referral records.
    """
    v_id = volunteer_id
    s_id = supervisor_id

    if actor:
        if actor.get("role") == "COHV":
            if volunteer_id and volunteer_id != actor["volunteer_id"]:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "You are not authorized to view referrals for other volunteers.",
                    },
                )
            v_id = actor.get("volunteer_id")
        elif actor.get("role") == "SUPERVISOR":
            if supervisor_id and supervisor_id != actor["supervisor_id"]:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "You are not authorized to view referrals for another supervisor.",
                    },
                )
            s_id = actor.get("supervisor_id")

    records = service.list_all_referrals(
        db, owner_volunteer_id=v_id, supervisor_id=s_id,
        limit=None if actor.get("role") == "SUPERVISOR" else 200,
    )
    return {
        "success": True,
        "message": "All records fetched successfully",
        "data": records,
    }


@router.get(
    "/{referral_id}",
    response_model=ReferralSingleResponse,
    status_code=status.HTTP_200_OK,
    summary="Get referral by ID",
)
def get_referral_record(
    referral_id: Annotated[
        int,
        Path(
            gt=0,
            le=2147483647,
            description="The referral ID to retrieve. Must be a positive integer greater than zero.",
        ),
    ],
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Retrieve a single referral by referral ID with server-side validation and authorization."""
    record = get_referral_by_id(
        db=db,
        referral_id=referral_id,
        volunteer_id=actor.get("volunteer_id"),
        supervisor_id=actor.get("supervisor_id"),
    )
    return {
        "success": True,
        "message": "Referral record fetched successfully",
        "data": record,
    }


@router.put(
    "/{referral_id}",
    response_model=ReferralSingleResponse,
    status_code=status.HTTP_200_OK,
    summary="Update referral record",
)
async def update_referral_record(
    request: Request,
    referral_id: Annotated[
        int,
        Path(
            gt=0,
            le=2147483647,
            description="The referral ID to update. Must be a positive integer greater than zero.",
        ),
    ],
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Update an existing referral record with server-side validation and authorization.
    - Omit `referral_institution_name` to keep it, send text to replace it, or JSON null to clear it.
    - COHV volunteer: can update their own referral fields (cannot verify or close).
    - SUPERVISOR: can update referrals within their jurisdiction (including verification_status, follow-up).
    - Validates facility, stream, village, and date order.
    """
    data = await parse_multipart_or_json(request, ReferralUpdate)
    updated = update_referral(
        db=db,
        referral_id=referral_id,
        data=data,
        actor=actor,
    )
    return {
        "success": True,
        "message": "Referral record updated successfully",
        "data": updated,
    }
