from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from fastapi import UploadFile
from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.common.attachments import AttachmentResponse


VerificationStatus = Literal[
    "SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED"
]


def _to_int_list(raw: Any) -> list[int] | None:
    """Coerce a department value (scalar, csv string, JSON list, or list) to a
    de-duplicated list of ints. Returns None only when nothing was provided."""
    if raw is None or raw == "":
        return None
    if isinstance(raw, int):
        return [raw]
    if isinstance(raw, str):
        s = raw.strip()
        if s.startswith("[") and s.endswith("]"):
            import json
            try:
                parsed = json.loads(s)
                if isinstance(parsed, list):
                    return list(dict.fromkeys(int(x) for x in parsed if str(x).strip().lstrip("-").isdigit()))
            except Exception:
                pass
        parts = [p.strip() for p in s.split(",")]
        return list(dict.fromkeys(int(p) for p in parts if p.lstrip("-").isdigit()))
    if isinstance(raw, (list, tuple, set)):
        out: list[int] = []
        for x in raw:
            if isinstance(x, int):
                out.append(x)
            elif isinstance(x, str) and x.strip().lstrip("-").isdigit():
                out.append(int(x.strip()))
        return list(dict.fromkeys(out))
    return None


def _normalize_department(values: dict) -> None:
    """Pick department_id from any of the accepted aliases and store as a list."""
    for k in ("department_id", "department_ids", "departments", "department"):
        if k in values and values[k] not in (None, ""):
            coerced = _to_int_list(values[k])
            if coerced is not None:
                values["department_id"] = coerced
                return


class SuccessStoryCreate(BaseModel):
    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)

    volunteer_id: int = Field(gt=0)
    client_ref: str | None = Field(default=None, min_length=1, max_length=64)
    device_id: str | None = Field(default=None, min_length=1, max_length=50)
    title: str = Field(min_length=1, max_length=250)
    story_date: date
    location_text: str | None = Field(default=None, max_length=250)
    one_health_issue: str = Field(min_length=1, max_length=250)
    situation: str = Field(min_length=1)
    action_taken: str = Field(min_length=1)
    department_id: list[int] | None = None
    department_other: str | None = Field(default=None, max_length=200)
    outcome: str = Field(min_length=1)
    community_benefit: str | None = None
    lessons_learned: str | None = None
    description: str | None = None
    is_innovation: bool = False
    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
    gps_accuracy_m: int | None = Field(default=None, ge=0)
    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
    photos: list[Any] = Field(default_factory=list)
    videos: list[Any] = Field(default_factory=list)
    documents: list[Any] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def blank_means_missing(cls, values):
        if isinstance(values, dict):
            _normalize_department(values)
            return {k: v for k, v in values.items() if v != ""}
        return values

    @model_validator(mode="after")
    def validate_story(self):
        if self.story_date > date.today():
            raise ValueError("story_date cannot be in the future.")
        if (self.latitude is None) != (self.longitude is None):
            raise ValueError("latitude and longitude must be provided together.")
        if self.latitude is None:
            if not self.gps_unavailable_reason:
                raise ValueError(
                    "gps_unavailable_reason is required without coordinates."
                )
            if self.gps_accuracy_m is not None:
                raise ValueError("gps_accuracy_m requires coordinates.")
        elif self.gps_unavailable_reason:
            raise ValueError("gps_unavailable_reason is not allowed with coordinates.")
        return self


class SuccessStoryUpdate(BaseModel):
    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)

    title: str | None = Field(default=None, min_length=1, max_length=250)
    story_date: date | None = None
    location_text: str | None = Field(default=None, max_length=250)
    one_health_issue: str | None = Field(default=None, min_length=1, max_length=250)
    situation: str | None = Field(default=None, min_length=1)
    action_taken: str | None = Field(default=None, min_length=1)
    department_id: list[int] | None = None
    department_other: str | None = Field(default=None, max_length=200)
    outcome: str | None = Field(default=None, min_length=1)
    community_benefit: str | None = None
    lessons_learned: str | None = None
    description: str | None = None
    is_innovation: bool | None = None
    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
    gps_accuracy_m: int | None = Field(default=None, ge=0)
    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
    verification_status: VerificationStatus | None = None
    photos: list[Any] = Field(default_factory=list)
    videos: list[Any] = Field(default_factory=list)
    documents: list[Any] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def blank_means_missing(cls, values):
        if isinstance(values, dict):
            _normalize_department(values)
            return {k: v for k, v in values.items() if v != ""}
        return values

    @model_validator(mode="after")
    def validate_story(self):
        if self.story_date and self.story_date > date.today():
            raise ValueError("story_date cannot be in the future.")
        if (self.latitude is not None or self.longitude is not None):
            if (self.latitude is None) != (self.longitude is None):
                raise ValueError("latitude and longitude must be provided together.")
            if self.gps_unavailable_reason:
                self.gps_unavailable_reason = None
        return self


class DepartmentResponse(BaseModel):
    department_id: int
    department_name: str


class SuccessStoryItem(BaseModel):
    story_id: int
    story_code: str
    volunteer_id: int
    volunteer_name: str
    title: str
    story_date: date
    location_text: str | None
    one_health_issue: str
    situation: str
    action_taken: str
    department_id: list[int] = Field(default_factory=list)
    department_ids: list[int] = Field(default_factory=list)
    department_name: list[str] = Field(default_factory=list)
    department_other: str | None
    outcome: str
    community_benefit: str | None
    lessons_learned: str | None
    description: str | None = None
    is_innovation: bool
    latitude: Decimal | None
    longitude: Decimal | None
    gps_accuracy_m: int | None
    gps_unavailable_reason: str | None
    verification_status: str
    captured_at: datetime
    created_at: datetime
    updated_at: datetime
    photos: list[AttachmentResponse] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def populate_department_aliases(cls, values):
        if isinstance(values, dict):
            d_ids = values.get("department_id")
            if d_ids is None:
                d_ids = values.get("department_ids")
            if d_ids is None:
                d_ids = []
            elif isinstance(d_ids, int):
                d_ids = [d_ids]
            elif not isinstance(d_ids, list):
                d_ids = list(d_ids)
            values["department_id"] = d_ids
            values["department_ids"] = d_ids
            d_names = values.get("department_name")
            if d_names is None:
                d_names = []
            elif isinstance(d_names, str):
                d_names = [d_names]
            elif not isinstance(d_names, list):
                d_names = list(d_names)
            values["department_name"] = d_names
        return values
    videos: list[AttachmentResponse] = Field(default_factory=list)
    documents: list[AttachmentResponse] = Field(default_factory=list)
    attachments: list[AttachmentResponse] = Field(default_factory=list)


class SuccessStoryResponse(BaseModel):
    message: str
    data: SuccessStoryItem


class SuccessStoryListQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)
    search: str | None = Field(default=None, max_length=100)
    department_id: int | None = Field(default=None, gt=0, le=32767)
    verification_status: VerificationStatus | None = None
    from_date: date | None = None
    to_date: date | None = None
    sort_by: Literal["story_date", "created_at", "updated_at"] = "story_date"
    sort_order: Literal["asc", "desc"] = "desc"

    @model_validator(mode="after")
    def validate_dates(self):
        if self.from_date and self.to_date and self.from_date > self.to_date:
            raise ValueError("from_date cannot be greater than to_date.")
        self.search = self.search or None
        return self


class SuccessStoryListPagination(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int


class SuccessStoryListData(BaseModel):
    items: list[SuccessStoryItem]
    pagination: SuccessStoryListPagination


class SuccessStoryListResponse(BaseModel):
    success: bool = True
    message: str = "Records fetched successfully"
    data: SuccessStoryListData


class SuccessStoryAllResponse(BaseModel):
    success: bool = True
    message: str = "All records fetched successfully"
    data: list[SuccessStoryItem]


class SuccessStorySingleResponse(BaseModel):
    success: bool = True
    message: str = "Success story record fetched successfully"
    data: SuccessStoryItem
