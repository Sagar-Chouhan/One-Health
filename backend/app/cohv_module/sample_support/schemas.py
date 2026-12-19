from datetime import date, datetime
from decimal import Decimal
from typing import Any, Literal

from fastapi import UploadFile
from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.master_module.lookups.schemas import (
    SampleTypeResponse,
)

from app.common.attachments import AttachmentResponse


Status = Literal[
    "SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED"
]


class SampleSupportCreate(BaseModel):
    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)

    volunteer_id: int | None = Field(default=None, gt=0)
    client_ref: str | None = Field(default=None, min_length=1, max_length=64)
    device_id: str | None = Field(default=None, min_length=1, max_length=50)
    sample_type_id: int = Field(gt=0, le=32767)
    sample_date: date
    sample_count: int = Field(gt=0)
    section: str | None = Field(default=None, max_length=150)
    description: str | None = None
    village_lgd_code: int | None = Field(default=None, gt=0)
    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
    gps_accuracy_m: int | None = Field(default=None, ge=0)
    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
    captured_at: datetime | None = None
    photos: list[Any] = Field(default_factory=list)
    videos: list[Any] = Field(default_factory=list)
    documents: list[Any] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def blank_means_missing(cls, values):
        if isinstance(values, dict):
            cleaned = {k: v for k, v in values.items() if v != ""}
            alias_map = {
                "photos": [
                    "photo", "photos", "images", "image", "sample_photo", "sample_photos",
                    "sample_image", "sample_images", "event_photo", "event_photos",
                ],
                "videos": [
                    "video", "videos", "sample_video", "sample_videos", "packaging_video", "packaging_videos",
                ],
                "documents": [
                    "document", "documents", "doc", "docs", "sample_document", "sample_documents",
                    "sample_doc", "sample_docs", "sample_file", "sample_files", "lab_manifest", "lab_report", "test_report",
                ],
            }
            for target, aliases in alias_map.items():
                if not cleaned.get(target):
                    found = []
                    for a in aliases:
                        if a in cleaned and cleaned[a]:
                            val = cleaned[a]
                            if isinstance(val, list):
                                found.extend(val)
                            else:
                                found.append(val)
                    if found:
                        cleaned[target] = found
            return cleaned
        return values

    @model_validator(mode="after")
    def validate_gps_and_date(self):
        if self.sample_date > date.today():
            raise ValueError("sample_date cannot be in the future.")
        if (self.latitude is None) != (self.longitude is None):
            raise ValueError("latitude and longitude must be provided together.")
        if self.latitude is None and not self.gps_unavailable_reason:
            self.gps_unavailable_reason = "GPS unavailable / not provided"
        if self.latitude is not None and self.gps_unavailable_reason:
            self.gps_unavailable_reason = None
        if self.latitude is None and self.gps_accuracy_m is not None:
            raise ValueError("gps_accuracy_m requires coordinates.")
        return self


class SampleSupportUpdate(BaseModel):
    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)

    sample_type_id: int | None = Field(default=None, gt=0, le=32767)
    sample_date: date | None = None
    sample_count: int | None = Field(default=None, gt=0)
    section: str | None = Field(default=None, max_length=150)
    description: str | None = None
    village_lgd_code: int | None = Field(default=None, gt=0)
    latitude: Decimal | None = Field(default=None, ge=-90, le=90, decimal_places=6)
    longitude: Decimal | None = Field(default=None, ge=-180, le=180, decimal_places=6)
    gps_accuracy_m: int | None = Field(default=None, ge=0)
    gps_unavailable_reason: str | None = Field(default=None, max_length=200)
    verification_status: Status | None = None
    photos: list[Any] = Field(default_factory=list)
    videos: list[Any] = Field(default_factory=list)
    documents: list[Any] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def blank_means_missing(cls, values):
        if isinstance(values, dict):
            cleaned = {k: v for k, v in values.items() if v != ""}
            alias_map = {
                "photos": ["photo", "photos", "images", "image", "sample_photo", "sample_photos"],
                "videos": ["video", "videos", "sample_video", "sample_videos"],
                "documents": ["document", "documents", "doc", "docs", "sample_document", "sample_documents"],
            }
            for target, aliases in alias_map.items():
                if not cleaned.get(target):
                    found = []
                    for a in aliases:
                        if a in cleaned and cleaned[a]:
                            val = cleaned[a]
                            if isinstance(val, list):
                                found.extend(val)
                            else:
                                found.append(val)
                    if found:
                        cleaned[target] = found
            return cleaned
        return values

    @model_validator(mode="after")
    def validate_gps_and_date(self):
        if self.sample_date and self.sample_date > date.today():
            raise ValueError("sample_date cannot be in the future.")
        if (self.latitude is not None or self.longitude is not None):
            if (self.latitude is None) != (self.longitude is None):
                raise ValueError("latitude and longitude must be provided together.")
            if self.gps_unavailable_reason:
                self.gps_unavailable_reason = None
        return self


class SampleSupportItem(BaseModel):
    sample_id: int
    sample_code: str
    volunteer_id: int
    volunteer_name: str
    cohv_type: str | None = None
    department_name: str | None = None
    sample_type_id: int
    sample_type_name: str
    sample_date: date
    sample_count: int
    section: str | None = None
    description: str | None = None
    village_lgd_code: int
    village_name: str
    latitude: float | None = None
    longitude: float | None = None
    gps_accuracy_m: int | None = None
    gps_unavailable_reason: str | None = None
    verification_status: str
    captured_at: datetime
    created_at: datetime
    photos: list[AttachmentResponse] = Field(default_factory=list)
    videos: list[AttachmentResponse] = Field(default_factory=list)
    documents: list[AttachmentResponse] = Field(default_factory=list)
    attachments: list[AttachmentResponse] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def populate_type_and_department(cls, data):
        if isinstance(data, dict):
            c_type = data.get("cohv_type") or data.get("department_name") or ""
            d_name = data.get("department_name") or data.get("cohv_type") or ""
            data["cohv_type"] = c_type
            data["department_name"] = d_name
        return data


class SampleSupportResponse(BaseModel):
    message: str
    sample_id: int | None = None
    sample_code: str | None = None
    verification_status: str | None = None
    photos: list[AttachmentResponse] = Field(default_factory=list)
    videos: list[AttachmentResponse] = Field(default_factory=list)
    documents: list[AttachmentResponse] = Field(default_factory=list)
    attachments: list[AttachmentResponse] = Field(default_factory=list)
    duplicate: bool = False
    data: SampleSupportItem | None = None

    @model_validator(mode="before")
    @classmethod
    def sync_top_level_and_data(cls, values):
        if isinstance(values, dict):
            data_item = values.get("data")
            if isinstance(data_item, dict):
                for k in ("sample_id", "sample_code", "verification_status", "photos", "videos", "documents", "attachments"):
                    if values.get(k) is None and k in data_item:
                        values[k] = data_item[k]
        return values


class SampleSupportListQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)
    search: str | None = Field(default=None, max_length=100)
    sample_type_id: int | None = Field(default=None, gt=0)
    volunteer_id: int | None = Field(default=None, gt=0)
    village_lgd_code: int | None = Field(default=None, gt=0)
    verification_status: Status | None = None
    from_date: date | None = None
    to_date: date | None = None
    sort_by: Literal["sample_date", "created_at"] = "sample_date"
    sort_order: Literal["asc", "desc"] = "desc"

    @model_validator(mode="after")
    def validate_dates(self):
        if self.from_date and self.to_date and self.from_date > self.to_date:
            raise ValueError("from_date cannot be greater than to_date.")
        self.search = self.search or None
        return self


class SampleSupportListResponse(BaseModel):
    success: bool = True
    message: str = "Records fetched successfully"
    data: dict


class SampleSupportAllResponse(BaseModel):
    success: bool = True
    message: str = "All records fetched successfully"
    data: list[SampleSupportItem]


class SampleSupportSingleResponse(BaseModel):
    success: bool = True
    message: str = "Sample support record fetched successfully"
    data: SampleSupportItem
