from fastapi import HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.master_module.lookups.models import ReferralFacilityMaster

def validate_facility(
    db: Session,
    facility_id: int,
    stream: str,
) -> ReferralFacilityMaster:
    statement = select(ReferralFacilityMaster).where(
        ReferralFacilityMaster.referral_facility_id == facility_id,
        func.upper(ReferralFacilityMaster.referral_stream) == stream.strip().upper(),
        ReferralFacilityMaster.is_active.is_(True),
    )

    facility = db.scalar(statement)

    if facility is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "code": "INVALID_REFERRAL_FACILITY",
                "message": (
                    "Selected facility is invalid, inactive, "
                    "or does not match referral stream."
                ),
            },
        )

    return facility


def get_facilities(
    db: Session,
    stream: str | None = None,
) -> list[ReferralFacilityMaster]:
    statement = (
        select(ReferralFacilityMaster)
        .where(
            ReferralFacilityMaster.is_active.is_(True),
        )
    )
    if stream and stream.strip():
        statement = statement.where(
            func.upper(ReferralFacilityMaster.referral_stream) == stream.strip().upper()
        )

    statement = statement.order_by(
        ReferralFacilityMaster.referral_stream,
        ReferralFacilityMaster.sort_order,
        ReferralFacilityMaster.referral_facility_id,
    )

    return db.scalars(statement).all()
