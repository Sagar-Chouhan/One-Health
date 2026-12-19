from datetime import date
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Response

from app.auth.state import get_current_state
from app.district_module.schemas import (
    DistrictPeriod, DistrictSummary, DistrictVolunteer,
    RecordPage, SupervisorPage, SupervisorPerformance, VolunteerPage,
)
from app.state_module.schemas import StateProfile
from app.state_module.service import StateService, get_state_service


def private_response(response: Response):
    response.headers['Cache-Control'] = 'private, no-store'


router = APIRouter(prefix='/api/state', tags=['State Nodal'], dependencies=[Depends(private_response)])
CurrentState = Annotated[StateProfile, Depends(get_current_state)]
Service = Annotated[StateService, Depends(get_state_service)]


def get_period(from_date: date | None = None, to_date: date | None = None) -> DistrictPeriod:
    if from_date and to_date and from_date > to_date:
        raise HTTPException(422, 'From date cannot be after To date.')
    return DistrictPeriod(from_date=from_date, to_date=to_date)


Period = Annotated[DistrictPeriod, Depends(get_period)]
Page = Annotated[int, Query(ge=1, le=1_000_000)]
PageSize = Annotated[int, Query(ge=1, le=100)]
VolunteerStatus = Literal['PENDING', 'ACTIVE', 'INACTIVE', 'SUSPENDED', 'REJECTED']


@router.get('/me', response_model=StateProfile)
def my_profile(state: CurrentState):
    return state


@router.get('/me/summary', response_model=DistrictSummary)
def state_summary(state: CurrentState, service: Service, period: Period):
    return service.summary(state, period)


@router.get('/me/supervisor-performance', response_model=list[SupervisorPerformance])
def supervisor_performance(state: CurrentState, service: Service, period: Period):
    return service.supervisor_performance(state, period)


@router.get('/me/supervisors', response_model=SupervisorPage)
def list_supervisors(state: CurrentState, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25):
    return service.supervisors(state, period, page, page_size)


@router.get('/me/supervisors/{supervisor_id}', response_model=SupervisorPerformance)
def supervisor_details(state: CurrentState, service: Service, period: Period, supervisor_id: int = Path(gt=0)):
    return service.supervisor(state, period, supervisor_id)


@router.get('/me/team', response_model=VolunteerPage)
@router.get('/me/volunteers', response_model=VolunteerPage)
def list_volunteers(
    state: CurrentState, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25,
    supervisor_id: int | None = Query(default=None, gt=0), status: VolunteerStatus | None = None,
):
    return service.volunteers(state, period, page=page, page_size=page_size, supervisor_id=supervisor_id, status=status)


@router.get('/me/volunteers/{volunteer_id}', response_model=DistrictVolunteer)
def volunteer_details(state: CurrentState, service: Service, period: Period, volunteer_id: int = Path(gt=0)):
    return service.volunteer(state, period, volunteer_id)


@router.get('/me/registrations', response_model=VolunteerPage)
def registrations(state: CurrentState, service: Service, page: Page = 1, page_size: PageSize = 25, status: VolunteerStatus | None = None):
    return service.registrations(state, page=page, page_size=page_size, status=status)


@router.get('/me/alerts')
def alerts(state: CurrentState, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25):
    return service.alerts(state, period, page=page, page_size=page_size)


@router.get('/me/verifications', response_model=RecordPage)
def verifications(
    state: CurrentState, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25,
    record_type: str | None = None,
):
    return service.verifications(state, period, page=page, page_size=page_size, record_type=record_type)


@router.get('/me/reports/{report_type}')
def module_report(state: CurrentState, service: Service, period: Period, report_type: str):
    return service.report(state, period, report_type)


@router.get('/me/stories')
def state_stories(state: CurrentState, service: Service, page: Page = 1, page_size: PageSize = 12):
    return service.stories(state, page=page, page_size=page_size)
