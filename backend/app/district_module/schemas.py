from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.common.dashboard_schemas import TeamActivity, TeamSummary


class DistrictProfile(BaseModel):
    model_config = ConfigDict(frozen=True)

    admin_id: int
    account_name: str
    email: str
    role_id: int
    role_code: Literal['DISTRICT_ADMIN'] = 'DISTRICT_ADMIN'
    state_lgd_code: int
    state_name: str
    district_lgd_code: int
    district_name: str


class DistrictPeriod(BaseModel):
    model_config = ConfigDict(extra='forbid')

    from_date: date | None = None
    to_date: date | None = None

    @model_validator(mode='after')
    def ordered_dates(self):
        if self.from_date and self.to_date and self.from_date > self.to_date:
            raise ValueError('From date cannot be after To date.')
        return self


class DistrictSummary(TeamSummary):
    supervisor_total: int
    active_supervisors: int
    inactive_supervisors: int
    unassigned_volunteers: int


class SupervisorPerformance(BaseModel):
    supervisor_id: int
    supervisor_code: str
    supervisor_name: str
    designation: str | None = None
    email: str | None = None
    department_id: int | None = None
    department_name: str | None = None
    state_lgd_code: int
    state_name: str | None = None
    district_lgd_code: int
    district_name: str | None = None
    block_lgd_code: int | None = None
    block_name: str | None = None
    is_active: bool
    team_total: int = 0
    active_volunteers: int = 0
    pending_approvals: int = 0
    awaiting_verification: int = 0
    verified_records: int = 0
    total_records: int = 0
    activity: TeamActivity = Field(default_factory=TeamActivity)


class DistrictVolunteer(BaseModel):
    volunteer_id: int
    volunteer_code: str
    volunteer_name: str
    status: str
    department_id: int | None = None
    department_name: str | None = None
    designation: str | None = None
    state_lgd_code: int
    state_name: str | None = None
    district_lgd_code: int
    district_name: str | None = None
    block_lgd_code: int | None = None
    block_name: str | None = None
    village_lgd_code: int | None = None
    village_name: str | None = None
    supervisor_id: int | None = None
    supervisor_code: str | None = None
    supervisor_name: str | None = None
    reg_latitude: float | None = None
    reg_longitude: float | None = None
    activity: TeamActivity = Field(default_factory=TeamActivity)


class VolunteerPage(BaseModel):
    data: list[DistrictVolunteer]
    total: int
    page: int
    page_size: int


class SupervisorPage(BaseModel):
    data: list[SupervisorPerformance]
    total: int
    page: int
    page_size: int


class DistrictRecord(BaseModel):
    record_type: str
    record_id: int
    record_code: str
    volunteer_id: int
    volunteer_code: str
    volunteer_name: str
    state_lgd_code: int | None = None
    state_name: str | None = None
    district_lgd_code: int | None = None
    district_name: str | None = None
    record_date: date
    verification_status: str
    escalation_count: int = 0
    escalated_to_nodal: bool = False
    latest_escalation_type: str | None = None


class RecordPage(BaseModel):
    data: list[DistrictRecord]
    total: int
    page: int
    page_size: int
