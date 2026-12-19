from datetime import datetime

from sqlalchemy import Boolean, DateTime, SmallInteger, String, func, text
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class ReferralFacilityMaster(Base):
    __tablename__ = "referral_facility_master"

    referral_facility_id: Mapped[int] = mapped_column(
        SmallInteger,
        primary_key=True,
    )

    referral_stream: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    referral_facility_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    is_other: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("false"),
    )

    sort_order: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        server_default=text("0"),
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("true"),
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
