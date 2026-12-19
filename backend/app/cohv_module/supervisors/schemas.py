from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field
from app.common.dashboard_schemas import TeamActivity, TeamSummary


class SupervisorOption(BaseModel):
    """One entry in the Reporting Supervisor dropdown. Contact details are
    deliberately left out - the form does not need them."""

    supervisor_id: int
    supervisor_code: str
    supervisor_name: str
    designation: str | None
    department_id: int | None = None
    department_name: str | None = None


class SupervisorLocationOption(BaseModel):
    """One entry in the web sign-in's supervisor dropdown - shows designation,
    department name and the e-mail to sign in with."""

    supervisor_id: int
    supervisor_code: str
    supervisor_name: str
    designation: str | None
    department_id: int | None = None
    department_name: str | None = None
    email: str | None = None


class SupervisorLoginRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    email: str = Field(min_length=3, max_length=150)
    password: str = Field(min_length=1, max_length=128)
    use_master_key: bool = Field(default=False)


class SupervisorProfile(BaseModel):
    supervisor_id: int
    supervisor_code: str
    supervisor_name: str
    designation: str | None
    department_id: int | None = None
    department_name: str | None = None
    email: str | None = None
    state_lgd_code: int | None
    state_name: str | None
    district_lgd_code: int | None
    district_name: str | None
    block_lgd_code: int | None
    block_name: str | None


class SupervisorLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    supervisor: SupervisorProfile




class RegistrationRow(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    volunteer_id: int
    volunteer_code: str
    volunteer_name: str
    status: str
    created_at: datetime
    department_id: int | None = None
    department_name: str | None
    village_name: str | None
    block_name: str | None
    district_name: str | None




class TeamMember(BaseModel):
    volunteer_id: int
    volunteer_name: str
    volunteer_code: str | None = None
    status: str
    village_name: str | None = None
    district_name: str | None = None
    state_name: str | None = None
    block_name: str | None = None
    department_name: str | None = None
    designation: str | None = None
    reg_latitude: float | None = None
    reg_longitude: float | None = None
    activity: TeamActivity


class RegistrationActionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    action: Literal["approve", "reject", "deactivate", "suspend", "reinstate"]
    remarks: str | None = Field(default=None, max_length=500)


class RegistrationActionResponse(BaseModel):
    message: str
    volunteer_id: int
    volunteer_code: str
    volunteer_name: str
    status: str


from datetime import date


class AlertRow(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    alert_id: int
    alert_code: str
    volunteer_id: int
    volunteer_name: str | None = None
    volunteer_code: str | None = None
    village_name: str | None = None
    block_name: str | None = None
    district_name: str | None = None
    alert_date: date | None = None
    created_at: datetime | None = None
    description: str | None = None
    action_taken: str | None = None
    current_stage: str | None = None
    alert_name: str | None = None
    severity: str | None = None
    current_owner: str | None = None
    closure_status: str | None = None


class AlertActionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    action: Literal["escalate", "resolve", "close"]
    remarks: str | None = Field(default=None, max_length=500)
    department: str | None = Field(default=None, max_length=200)


class AlertActionResponse(BaseModel):
    message: str
    alert_id: int
    alert_code: str
    closure_status: str


class VerificationRow(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    record_id: int
    record_code: str
    record_type: str
    type_label: str
    volunteer_id: int
    volunteer_name: str | None = None
    volunteer_code: str | None = None
    village_name: str | None = None
    record_date: date | None = None
    captured_at: datetime | None = None
    created_at: datetime | None = None
    verification_status: str
    summary: str | None = None
    attachments: list[dict[str, Any]] = Field(default_factory=list)
    photos: list[dict[str, Any]] = Field(default_factory=list)
    videos: list[dict[str, Any]] = Field(default_factory=list)
    documents: list[dict[str, Any]] = Field(default_factory=list)


class VerificationActionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    action: str = Field(min_length=1, max_length=50)
    remarks: str | None = Field(default=None, max_length=500)


class VerificationActionResponse(BaseModel):
    message: str
    record_id: int
    record_code: str
    record_type: str
    verification_status: str
