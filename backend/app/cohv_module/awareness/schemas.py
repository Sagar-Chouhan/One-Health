from datetime import date, datetime
from decimal import Decimal
import json
from typing import Any, Literal

from fastapi import UploadFile
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


VerificationStatus = Literal[
    "SUBMITTED", "UNDER_REVIEW", "VERIFIED", "RETURNED", "ESCALATED", "CLOSED", "EDITED"
]


import re


def _normalize_int_list(raw: Any) -> list[int] | None:
    if raw is None or raw == "":
        return None
    if isinstance(raw, int):
        return [raw]
    if isinstance(raw, (list, tuple, set)):
        res = []
        for x in raw:
            if x is None or str(x).strip() == "":
                continue
            if isinstance(x, int):
                res.append(x)
            elif isinstance(x, str):
                s = x.strip()
                if (s.startswith("[") and s.endswith("]")) or (s.startswith("(") and s.endswith(")")):
                    try:
                        p = json.loads(s)
                        if isinstance(p, list):
                            res.extend([int(i) for i in p if i is not None and str(i).strip().isdigit()])
                            continue
                    except Exception:
                        pass
                for part in s.split(","):
                    p_str = part.strip()
                    if p_str.isdigit() or (p_str.startswith("-") and p_str[1:].isdigit()):
                        res.append(int(p_str))
        # Deduplicate while preserving selection order
        return list(dict.fromkeys(res))
    if isinstance(raw, str):
        s = raw.strip()
        if (s.startswith("[") and s.endswith("]")) or (s.startswith("(") and s.endswith(")")):
            try:
                p = json.loads(s)
                if isinstance(p, list):
                    return list(dict.fromkeys([int(x) for x in p if x is not None and str(x).strip().isdigit()]))
            except Exception:
                pass
        parts = [int(p.strip()) for p in s.split(",") if p.strip().isdigit() or (p.strip().startswith("-") and p.strip()[1:].isdigit())]
        return list(dict.fromkeys(parts)) if parts else []
    return None


def _extract_alias_int_list(
    values: dict,
    alias_names: tuple[str, ...],
    field_name: str,
) -> tuple[bool, list[int] | None]:
    """Extracts int list from aliases. Plural/multi-item array takes precedence over singular fallback."""
    found_by_norm: dict[str, list[int]] = {}
    has_explicit_empty = False

    for k, v in list(values.items()):
        norm_k = re.sub(r"(\[\d*\]|\.\d+|\_\d+)$", "", k.lower().strip())
        if norm_k in alias_names:
            if v is None:
                continue
            if v == "" or v == []:
                has_explicit_empty = True
                continue
            parsed = _normalize_int_list(v)
            if parsed is not None:
                if norm_k not in found_by_norm:
                    found_by_norm[norm_k] = []
                found_by_norm[norm_k].extend(parsed)

    if not found_by_norm:
        if has_explicit_empty:
            return True, []
        return False, None

    # Deduplicate within each alias key
    for k in found_by_norm:
        found_by_norm[k] = list(dict.fromkeys(found_by_norm[k]))

    # Categorize into plural keys (e.g. awareness_topic_ids, topic_ids, department_ids, topics, departments)
    # and singular keys (e.g. awareness_topic_id, department_id, topic_id)
    plural_keys = [k for k in found_by_norm if k.endswith("s") and found_by_norm[k]]
    singular_keys = [k for k in found_by_norm if not k.endswith("s") and found_by_norm[k]]

    # If mobile client sent plural array(s), prefer plural over singular legacy fallback
    if plural_keys:
        primary_plural = plural_keys[0]
        primary_set = set(found_by_norm[primary_plural])
        for other_p in plural_keys[1:]:
            if primary_set != set(found_by_norm[other_p]):
                raise ValueError(
                    f"Conflicting values provided for {field_name} across aliases: '{primary_plural}'={found_by_norm[primary_plural]} vs '{other_p}'={found_by_norm[other_p]}."
                )
        return True, found_by_norm[primary_plural]

    # If only singular keys were provided:
    if singular_keys:
        longest_key = max(singular_keys, key=lambda k: len(found_by_norm[k]))
        longest_set = set(found_by_norm[longest_key])
        for other_k in singular_keys:
            other_set = set(found_by_norm[other_k])
            if other_set != longest_set and not other_set.issubset(longest_set):
                raise ValueError(
                    f"Conflicting values provided for {field_name} across aliases: '{longest_key}'={found_by_norm[longest_key]} vs '{other_k}'={found_by_norm[other_k]}."
                )
        return True, found_by_norm[longest_key]

    return False, None


def _extract_alias_str(
    values: dict,
    alias_names: tuple[str, ...],
    field_name: str,
) -> tuple[bool, str | None]:
    """Extracts string from aliases and detects conflicting distinct inputs."""
    found: dict[str, str] = {}
    for k, v in values.items():
        norm_k = k.lower().strip()
        if norm_k in alias_names and v not in (None, "", "null", "undefined"):
            s_val = str(v).strip()
            if s_val:
                found[norm_k] = s_val

    if not found:
        return False, None

    keys = list(found.keys())
    if len(keys) > 1:
        first_k = keys[0]
        first_val = found[first_k]
        for other_k in keys[1:]:
            if found[other_k] != first_val:
                raise ValueError(
                    f"Conflicting values provided for {field_name} across aliases: '{first_k}' vs '{other_k}'."
                )

    return True, found[keys[0]]


def _extract_alias_scalar_int(
    values: dict,
    alias_names: tuple[str, ...],
    field_name: str,
) -> tuple[bool, int | None]:
    """Extracts scalar int from aliases and detects conflicting distinct inputs."""
    found: dict[str, int] = {}
    for k, v in values.items():
        norm_k = k.lower().strip()
        if norm_k in alias_names and v not in (None, "", "null", "undefined"):
            try:
                found[norm_k] = int(v)
            except (ValueError, TypeError):
                pass

    if not found:
        return False, None

    keys = list(found.keys())
    if len(keys) > 1:
        first_k = keys[0]
        first_val = found[first_k]
        for other_k in keys[1:]:
            if found[other_k] != first_val:
                raise ValueError(
                    f"Conflicting values provided for {field_name} across aliases: '{first_k}' ({first_val}) vs '{other_k}' ({found[other_k]})."
                )

    return True, found[keys[0]]


class AwarenessActivityCreate(BaseModel):
    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)

    client_ref: str | None = Field(default=None, min_length=1, max_length=64)
    device_id: str | None = Field(default=None, min_length=1, max_length=50)
    awareness_activity_id: int = Field(gt=0, le=32767)
    activity_date: date
    village_lgd_code: int = Field(gt=0)
    people_reached: int | None = Field(default=None, ge=0)
    awareness_topic_id: list[int] | None = None
    topic_other: str | None = Field(default=None, max_length=200)
    department_id: list[int] | None = None
    department_other: str | None = Field(default=None, max_length=200)
    description: str | None = None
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
            # 1. Activity ID aliases
            found_act, act_id = _extract_alias_scalar_int(
                values,
                ("awareness_activity_id", "activity_id", "activity_type_id", "awareness_activity_type_id"),
                "awareness_activity_id",
            )
            if found_act:
                values["awareness_activity_id"] = act_id

            # 2. Village code aliases
            found_vil, vil_id = _extract_alias_scalar_int(
                values,
                ("village_lgd_code", "village_code", "village_id"),
                "village_lgd_code",
            )
            if found_vil:
                values["village_lgd_code"] = vil_id

            # 3. Description aliases
            found_desc, desc_val = _extract_alias_str(
                values,
                ("description", "remarks", "remark", "notes", "activity_description", "desc", "details", "comments"),
                "description",
            )
            if found_desc:
                values["description"] = desc_val

            # 4. Topic aliases
            found_topics, topic_list = _extract_alias_int_list(
                values,
                ("awareness_topic_id", "awareness_topic_ids", "topic_id", "topic_ids", "topics", "awareness_topics"),
                "awareness_topic_id",
            )
            if found_topics:
                values["awareness_topic_id"] = topic_list

            # 5. Department aliases
            found_depts, dept_list = _extract_alias_int_list(
                values,
                ("department_id", "department_ids", "departments"),
                "department_id",
            )
            if found_depts:
                values["department_id"] = dept_list

            return {k: v for k, v in values.items() if v != ""}
        return values

    @model_validator(mode="after")
    def validate_form(self):
        if self.activity_date > date.today():
            raise ValueError("activity_date cannot be in the future.")
        if (self.latitude is None) != (self.longitude is None):
            raise ValueError("latitude and longitude must be provided together.")
        if self.latitude is None and not self.gps_unavailable_reason:
            raise ValueError("gps_unavailable_reason is required without coordinates.")
        if self.latitude is not None and self.gps_unavailable_reason:
            raise ValueError("gps_unavailable_reason is not allowed with coordinates.")
        return self


class AwarenessActivityUpdate(BaseModel):
    model_config = ConfigDict(extra="ignore", str_strip_whitespace=True)

    awareness_activity_id: int | None = Field(default=None, gt=0, le=32767)
    activity_date: date | None = None
    village_lgd_code: int | None = Field(default=None, gt=0)
    people_reached: int | None = Field(default=None, ge=0)
    awareness_topic_id: list[int] | None = None
    topic_other: str | None = Field(default=None, max_length=200)
    department_id: list[int] | None = None
    department_other: str | None = Field(default=None, max_length=200)
    description: str | None = None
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
            # 1. Activity ID aliases
            found_act, act_id = _extract_alias_scalar_int(
                values,
                ("awareness_activity_id", "activity_id", "activity_type_id", "awareness_activity_type_id"),
                "awareness_activity_id",
            )
            if found_act:
                values["awareness_activity_id"] = act_id

            # 2. Village code aliases
            found_vil, vil_id = _extract_alias_scalar_int(
                values,
                ("village_lgd_code", "village_code", "village_id"),
                "village_lgd_code",
            )
            if found_vil:
                values["village_lgd_code"] = vil_id

            # 3. Description aliases
            found_desc, desc_val = _extract_alias_str(
                values,
                ("description", "remarks", "remark", "notes", "activity_description", "desc", "details", "comments"),
                "description",
            )
            if found_desc:
                values["description"] = desc_val

            # 4. Topic aliases
            found_topics, topic_list = _extract_alias_int_list(
                values,
                ("awareness_topic_id", "awareness_topic_ids", "topic_id", "topic_ids", "topics", "awareness_topics"),
                "awareness_topic_id",
            )
            if found_topics:
                values["awareness_topic_id"] = topic_list

            # 5. Department aliases
            found_depts, dept_list = _extract_alias_int_list(
                values,
                ("department_id", "department_ids", "departments"),
                "department_id",
            )
            if found_depts:
                values["department_id"] = dept_list

            return {k: v for k, v in values.items() if v != ""}
        return values

    @model_validator(mode="after")
    def validate_form(self):
        if self.activity_date and self.activity_date > date.today():
            raise ValueError("activity_date cannot be in the future.")
        if (self.latitude is not None or self.longitude is not None):
            if (self.latitude is None) != (self.longitude is None):
                raise ValueError("latitude and longitude must be provided together.")
            if self.gps_unavailable_reason:
                self.gps_unavailable_reason = None
        return self


class AwarenessAttachment(BaseModel):
    attachment_id: int
    file_kind: str
    file_name: str
    storage_path: str | None = None
    mime_type: str | None = None
    size_bytes: int
    caption: str | None = None
    url: str | None = None
    file_url: str | None = None


class AwarenessActivityItem(BaseModel):
    awareness_id: int
    awareness_code: str
    volunteer_id: int
    volunteer_name: str
    awareness_activity_id: int
    awareness_activity_name: str
    activity_date: date
    village_lgd_code: int
    village_name: str
    people_reached: int | None
    awareness_topic_id: list[int] = Field(default_factory=list)
    topic_id: list[int] = Field(default_factory=list)
    topic_ids: list[int] = Field(default_factory=list)
    awareness_topic_name: list[str] = Field(default_factory=list)
    topic_name: list[str] = Field(default_factory=list)
    topic_other: str | None
    department_id: list[int] = Field(default_factory=list)
    department_ids: list[int] = Field(default_factory=list)
    department_name: list[str] = Field(default_factory=list)
    department_other: str | None
    description: str | None = None
    remarks: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    gps_accuracy_m: int | None = None
    gps_unavailable_reason: str | None = None
    verification_status: str
    captured_at: datetime
    created_at: datetime
    photos: list[AwarenessAttachment] = Field(default_factory=list)
    videos: list[AwarenessAttachment] = Field(default_factory=list)
    documents: list[AwarenessAttachment] = Field(default_factory=list)
    attachments: list[AwarenessAttachment] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def populate_aliases(cls, values):
        if isinstance(values, dict):
            # Sync awareness_topic_id <-> topic_id <-> topic_ids
            t_ids = values.get("awareness_topic_id")
            if t_ids is None:
                t_ids = values.get("topic_id") or values.get("topic_ids")
            if t_ids is None:
                t_ids = []
            elif isinstance(t_ids, int):
                t_ids = [t_ids]
            elif not isinstance(t_ids, list):
                t_ids = list(t_ids)
            values["awareness_topic_id"] = t_ids
            values["topic_id"] = t_ids
            values["topic_ids"] = t_ids

            # Sync awareness_topic_name <-> topic_name
            t_names = values.get("awareness_topic_name")
            if t_names is None:
                t_names = values.get("topic_name")
            if t_names is None:
                t_names = []
            elif isinstance(t_names, str):
                t_names = [t_names]
            elif not isinstance(t_names, list):
                t_names = list(t_names)
            values["awareness_topic_name"] = t_names
            values["topic_name"] = t_names

            # Sync department_id <-> department_ids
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

            # Sync description <-> remarks
            desc = values.get("description")
            if desc is None:
                desc = values.get("remarks")
            values["description"] = desc
            values["remarks"] = desc
        return values

    @field_validator("awareness_topic_id", "topic_id", "topic_ids", "department_id", "department_ids", mode="before")
    @classmethod
    def normalize_int_lists(cls, v):
        if v is None:
            return []
        if isinstance(v, int):
            return [v]
        return list(v)

    @field_validator("awareness_topic_name", "topic_name", "department_name", mode="before")
    @classmethod
    def normalize_str_lists(cls, v):
        if v is None:
            return []
        if isinstance(v, str):
            return [v]
        return list(v)


class AwarenessActivityResponse(BaseModel):
    message: str
    awareness_id: int
    awareness_code: str
    verification_status: str
    awareness_activity_id: int | None = None
    awareness_activity_name: str | None = None
    activity_name: str | None = None
    activity_date: date | None = None
    village_lgd_code: int | None = None
    village_name: str | None = None
    people_reached: int | None = None
    volunteer_id: int | None = None
    volunteer_name: str | None = None
    topic_other: str | None = None
    department_other: str | None = None
    department_id: list[int] = Field(default_factory=list)
    department_ids: list[int] = Field(default_factory=list)
    department_name: list[str] = Field(default_factory=list)
    awareness_topic_id: list[int] = Field(default_factory=list)
    topic_id: list[int] = Field(default_factory=list)
    topic_ids: list[int] = Field(default_factory=list)
    awareness_topic_name: list[str] = Field(default_factory=list)
    topic_name: list[str] = Field(default_factory=list)
    description: str | None = None
    remarks: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    gps_accuracy_m: int | None = None
    gps_unavailable_reason: str | None = None
    captured_at: datetime | None = None
    created_at: datetime | None = None
    photos: list[AwarenessAttachment] = Field(default_factory=list)
    videos: list[AwarenessAttachment] = Field(default_factory=list)
    documents: list[AwarenessAttachment] = Field(default_factory=list)
    attachments: list[AwarenessAttachment] | int = Field(default_factory=list)
    duplicate: bool = False

    @model_validator(mode="before")
    @classmethod
    def populate_aliases(cls, values):
        if isinstance(values, dict):
            # Sync activity name
            act_name = values.get("awareness_activity_name") or values.get("activity_name")
            values["awareness_activity_name"] = act_name
            values["activity_name"] = act_name

            # Sync awareness_topic_id <-> topic_id <-> topic_ids
            t_ids = values.get("awareness_topic_id")
            if t_ids is None:
                t_ids = values.get("topic_id") or values.get("topic_ids")
            if t_ids is None:
                t_ids = []
            elif isinstance(t_ids, int):
                t_ids = [t_ids]
            elif not isinstance(t_ids, list):
                t_ids = list(t_ids)
            values["awareness_topic_id"] = t_ids
            values["topic_id"] = t_ids
            values["topic_ids"] = t_ids

            # Sync awareness_topic_name <-> topic_name
            t_names = values.get("awareness_topic_name")
            if t_names is None:
                t_names = values.get("topic_name")
            if t_names is None:
                t_names = []
            elif isinstance(t_names, str):
                t_names = [t_names]
            elif not isinstance(t_names, list):
                t_names = list(t_names)
            values["awareness_topic_name"] = t_names
            values["topic_name"] = t_names

            # Sync department_id <-> department_ids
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

            # Sync department_name
            d_names = values.get("department_name") or []
            if isinstance(d_names, str):
                d_names = [d_names]
            elif not isinstance(d_names, list):
                d_names = list(d_names)
            values["department_name"] = d_names

            # Sync description <-> remarks
            desc = values.get("description")
            if desc is None:
                desc = values.get("remarks")
            values["description"] = desc
            values["remarks"] = desc
        return values


class AwarenessListQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)
    search: str | None = Field(default=None, max_length=100)
    awareness_activity_id: int | None = Field(default=None, gt=0)
    village_lgd_code: int | None = Field(default=None, gt=0)
    department_id: int | None = Field(default=None, gt=0)
    verification_status: VerificationStatus | None = None
    from_date: date | None = None
    to_date: date | None = None
    sort_by: Literal["activity_date", "created_at"] = "activity_date"
    sort_order: Literal["asc", "desc"] = "desc"

    @model_validator(mode="after")
    def validate_dates(self):
        if self.from_date and self.to_date and self.from_date > self.to_date:
            raise ValueError("from_date cannot be greater than to_date.")
        self.search = self.search or None
        return self


class AwarenessListPagination(BaseModel):
    page: int
    page_size: int
    total_records: int
    total_pages: int


class AwarenessListData(BaseModel):
    items: list[AwarenessActivityItem]
    pagination: AwarenessListPagination


class AwarenessListResponse(BaseModel):
    success: bool = True
    message: str = "Records fetched successfully"
    data: AwarenessListData


class AwarenessAllResponse(BaseModel):
    success: bool = True
    message: str = "All records fetched successfully"
    data: list[AwarenessActivityItem]


class AwarenessSingleResponse(BaseModel):
    success: bool = True
    message: str = "Awareness activity fetched successfully"
    data: AwarenessActivityItem
