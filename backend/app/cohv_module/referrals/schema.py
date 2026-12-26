from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Any, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)
from app.master_module.lookups.schemas import (
    ReferralStream,
    ReferralFacilityResponse,
)


class ReferralCreate(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        str_strip_whitespace=True,
    )

    volunteer_id: int | None = Field(default=None, gt=0)

    client_ref: str | None = Field(
        default=None,
        min_length=1,
        max_length=64,
    )

    device_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=50,
    )

    referral_stream: ReferralStream

    referral_institution_name: str | None = None
    referral_facility_id: int = Field(
        gt=0,
        le=32767,
    )

    event_report_id: int | None = Field(
        default=None,
        gt=0,
    )

    village_lgd_code: int | None = Field(default=None, gt=0)

    event_date: date
    referral_date: date

    reason: str | None = Field(
        default=None,
        max_length=5000,
    )

    description: str | None = Field(
        default=None,
    )

    is_followed_up: bool = False
    followed_up_at: datetime | None = None

    latitude: Decimal | None = Field(
        default=None,
        ge=Decimal("-90"),
        le=Decimal("90"),
    )

    longitude: Decimal | None = Field(
        default=None,
        ge=Decimal("-180"),
        le=Decimal("180"),
    )

    gps_accuracy_m: int | None = Field(
        default=None,
        ge=0,
        le=100000,
    )

    gps_unavailable_reason: str | None = Field(
        default=None,
        max_length=200,
    )

    captured_at: datetime | None = None
    photos: list[Any] = Field(default_factory=list)
    videos: list[Any] = Field(default_factory=list)
    documents: list[Any] = Field(default_factory=list)

    @field_validator("referral_stream", mode="before")
    @classmethod
    def normalize_stream(cls, value):
        if isinstance(value, str):
            return value.strip().upper()
        return value

    @model_validator(mode="before")
    @classmethod
    def blank_means_missing(cls, values):
        if isinstance(values, dict):
            if "reason_for_referral" in values and "reason" not in values:
                values["reason"] = values["reason_for_referral"]
            if "description" not in values:
                for k in ("remarks", "remark", "notes", "referral_description", "desc", "details", "comments"):
                    if k in values and values[k] not in (None, "", "null", "undefined"):
                        values["description"] = values[k]
                        break
            clean = {k: v for k, v in values.items() if v != ""}
            if not clean.get("latitude") and not clean.get("longitude") and not clean.get("gps_unavailable_reason"):
                clean["gps_unavailable_reason"] = "Web portal submission"
            return clean
        return values

    @field_validator("is_followed_up", mode="before")
    @classmethod
    def parse_bool_followed_up(cls, value):
        if isinstance(value, str):
            return value.strip().lower() in ("true", "1", "yes", "t")
        return bool(value) if value is not None else False

    @field_validator("reason")
    @classmethod
    def validate_reason(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("Reason cannot be blank")

        return value

    @field_validator(
        "client_ref",
        "device_id",
        "gps_unavailable_reason",
    )
    @classmethod
    def validate_optional_text(
        cls,
        value: str | None,
    ) -> str | None:
        if value is None:
            return None

        value = value.strip()

        return value or None

    @model_validator(mode="after")
    def validate_referral(self):
        # Referral date should not be before the event date.
        if self.referral_date < self.event_date:
            raise ValueError(
                "Referral date cannot be before event date"
            )

        # Latitude and longitude must be supplied together.
        if (self.latitude is None) != (self.longitude is None):
            raise ValueError(
                "Latitude and longitude must be provided together"
            )

        coordinates_missing = (
            self.latitude is None
            and self.longitude is None
        )

        # If GPS coordinates are unavailable, reason is mandatory.
        if coordinates_missing and not self.gps_unavailable_reason:
            raise ValueError(
                "GPS unavailable reason is required "
                "when coordinates are missing"
            )

        # If GPS coordinates exist, unavailable reason should be absent.
        if (
            not coordinates_missing
            and self.gps_unavailable_reason
        ):
            raise ValueError(
                "GPS unavailable reason must be empty "
                "when coordinates are provided"
            )

        # captured_at must contain timezone information.
        if (
            self.captured_at is not None
            and self.captured_at.tzinfo is None
        ):
            raise ValueError(
                "captured_at must include timezone information"
            )

        # GPS accuracy is not meaningful without coordinates.
        if (
            coordinates_missing
            and self.gps_accuracy_m is not None
        ):
            raise ValueError(
                "GPS accuracy cannot be provided "
                "when GPS coordinates are missing"
            )

        return self


class ReferralUpdate(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        str_strip_whitespace=True,
    )

    referral_stream: ReferralStream | None = None
    referral_facility_id: int | None = Field(default=None, gt=0, le=32767)
    referral_institution_name: str | None = None
    reason: str | None = Field(default=None, max_length=5000)
    reason_for_referral: str | None = Field(default=None, max_length=5000)
    description: str | None = None
    is_followed_up: bool | None = None
    followed_up_at: datetime | None = None
    verification_status: str | None = Field(
        default=None,
        description="One of: SUBMITTED, UNDER_REVIEW, VERIFIED, RETURNED, ESCALATED, CLOSED, EDITED",
    )
    event_date: date | None = None
    referral_date: date | None = None
    village_lgd_code: int | None = Field(default=None, gt=0)
    latitude: Decimal | None = Field(default=None, ge=-90, le=90)
    longitude: Decimal | None = Field(default=None, ge=-180, le=180)
    gps_accuracy_m: int | None = Field(default=None, ge=0)
    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
    photos: list[Any] = Field(default_factory=list)
    videos: list[Any] = Field(default_factory=list)
    documents: list[Any] = Field(default_factory=list)

    @field_validator("referral_stream", mode="before")
    @classmethod
    def normalize_stream(cls, value):
        if isinstance(value, str):
            return value.strip().upper()
        return value

    @field_validator("verification_status")
    @classmethod
    def validate_verification_status(cls, value: str | None) -> str | None:
        if value is None:
            return None
        allowed = {"SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED", "EDITED"}
        val_upper = value.strip().upper()
        if val_upper not in allowed:
            raise ValueError(f"Invalid verification_status. Allowed values: {', '.join(sorted(allowed))}")
        return val_upper

    @field_validator("is_followed_up", mode="before")
    @classmethod
    def parse_bool_followed_up(cls, value):
        if isinstance(value, str):
            return value.strip().lower() in ("true", "1", "yes", "t")
        return bool(value) if value is not None else None

    @field_validator("reason")
    @classmethod
    def validate_reason(cls, value: str | None) -> str | None:
        if value is None:
            return None
        val = value.strip()
        return val if val else None

    @model_validator(mode="before")
    @classmethod
    def blank_means_missing(cls, values):
        if isinstance(values, dict):
            if "reason_for_referral" in values and "reason" not in values:
                values["reason"] = values["reason_for_referral"]
            if "description" not in values:
                for k in ("remarks", "remark", "notes", "referral_description", "desc", "details", "comments"):
                    if k in values and values[k] not in (None, "", "null", "undefined"):
                        values["description"] = values[k]
                        break
            return {k: v for k, v in values.items() if v != ""}
        return values


class ReferralAttachment(BaseModel):
    attachment_id: int
    file_kind: str
    file_name: str
    storage_path: str | None = None
    mime_type: str | None = None
    size_bytes: int
    caption: str | None = None
    url: str | None = None
    file_url: str | None = None


class ReferralResponse(BaseModel):
    referral_id: int
    referral_code: str
    volunteer_id: int
    referral_stream: ReferralStream
    referral_facility_id: int
    referral_institution_name: str | None = None
    village_lgd_code: int
    event_date: date
    referral_date: date
    reason: str | None = None
    description: str | None = None
    is_followed_up: bool
    verification_status: str
    created_at: datetime
    photos: list[ReferralAttachment] = Field(default_factory=list)
    videos: list[ReferralAttachment] = Field(default_factory=list)
    documents: list[ReferralAttachment] = Field(default_factory=list)
    attachments: list[ReferralAttachment] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


class ReferralListItem(BaseModel):
    referral_id: int
    referral_code: str
    volunteer_id: int
    volunteer_name: str
    referral_stream: ReferralStream
    referral_facility_id: int
    referral_facility_name: str
    referral_institution_name: str | None = None
    village_lgd_code: int
    village_name: str
    state_lgd_code: int
    district_lgd_code: int
    block_lgd_code: int
    event_date: date
    referral_date: date
    reason: str | None = None
    description: str | None = None
    is_followed_up: bool
    verification_status: str
    created_at: datetime
    photos: list[ReferralAttachment] = Field(default_factory=list)
    videos: list[ReferralAttachment] = Field(default_factory=list)
    documents: list[ReferralAttachment] = Field(default_factory=list)
    attachments: list[ReferralAttachment] = Field(default_factory=list)


class ReferralListData(BaseModel):
    items: list[ReferralListItem]
    pagination: dict


class ReferralListResponse(BaseModel):
    success: bool = True
    message: str = "Records fetched successfully"
    data: ReferralListData


class ReferralAllResponse(BaseModel):
    success: bool = True
    message: str = "All records fetched successfully"
    data: list[ReferralListItem]


class ReferralDetail(BaseModel):
    referral_id: int
    referral_code: str
    volunteer_id: int
    volunteer_name: str | None = None
    volunteer_code: str | None = None
    client_ref: str | None = None
    device_id: str | None = None
    referral_stream: ReferralStream
    referral_facility_id: int
    referral_facility_name: str | None = None
    referral_institution_name: str | None = None
    facility_is_other: bool | None = None
    event_report_id: int | None = None
    village_lgd_code: int
    village_name: str | None = None
    gram_panchayat_name: str | None = None
    block_name: str | None = None
    district_name: str | None = None
    state_name: str | None = None
    state_lgd_code: int | None = None
    district_lgd_code: int | None = None
    block_lgd_code: int | None = None
    event_date: date
    referral_date: date
    reason: str | None = None
    description: str | None = None
    is_followed_up: bool
    followed_up_at: datetime | None = None
    latitude: Decimal | None = None
    longitude: Decimal | None = None
    gps_accuracy_m: int | None = None
    gps_unavailable_reason: str | None = None
    captured_at: datetime | None = None
    verification_status: str
    created_at: datetime
    updated_at: datetime | None = None
    photos: list[ReferralAttachment] = Field(default_factory=list)
    videos: list[ReferralAttachment] = Field(default_factory=list)
    documents: list[ReferralAttachment] = Field(default_factory=list)
    attachments: list[ReferralAttachment] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)


class ReferralSingleResponse(BaseModel):
    success: bool = True
    message: str = "Referral record fetched successfully"
    data: ReferralDetail
