from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.auth.nohm import get_current_nohm
from app.database.session import get_db
from app.district_module.schemas import (
    DistrictSummary, DistrictVolunteer, RecordPage, SupervisorPage,
    SupervisorPerformance, VolunteerPage,
)
from app.nohm_module.schemas import NohmProfile
from app.nohm_module.service import NohmService, get_nohm_service
from app.state_module.router import Page, PageSize, Period, VolunteerStatus, private_response

router = APIRouter(prefix='/api/nohm', tags=['NOHM / NCDC'], dependencies=[Depends(private_response)])
CurrentNohm = Annotated[NohmProfile, Depends(get_current_nohm)]
Database = Annotated[Session, Depends(get_db)]
Service = Annotated[NohmService, Depends(get_nohm_service)]


def get_scope(
    nohm: CurrentNohm, db: Database,
    state_lgd_code: int | None = Query(default=None, gt=0),
    district_lgd_code: int | None = Query(default=None, gt=0),
) -> NohmProfile:
    if district_lgd_code is not None and state_lgd_code is None:
        raise HTTPException(422, 'Select a state before selecting a district.')
    if state_lgd_code is None:
        return nohm
    state_name = db.execute(text('''
        SELECT state_name FROM public.state_master WHERE state_lgd_code = :state AND is_active
    '''), {'state': state_lgd_code}).scalar_one_or_none()
    if state_name is None:
        raise HTTPException(404, 'Active state not found.')
    district_name = None
    if district_lgd_code is not None:
        district_name = db.execute(text('''
            SELECT district_name FROM public.district_master
            WHERE district_lgd_code = :district AND state_lgd_code = :state AND is_active
        '''), {'state': state_lgd_code, 'district': district_lgd_code}).scalar_one_or_none()
        if district_name is None:
            raise HTTPException(404, 'Active district not found in the selected state.')
    return nohm.model_copy(update={
        'state_lgd_code': state_lgd_code, 'state_name': state_name,
        'district_lgd_code': district_lgd_code, 'district_name': district_name,
    })


Scope = Annotated[NohmProfile, Depends(get_scope)]


@router.get('/me', response_model=NohmProfile)
def my_profile(nohm: CurrentNohm):
    return nohm


@router.get('/states')
def list_states(nohm: CurrentNohm, db: Database):
    return [dict(row) for row in db.execute(text('''
        SELECT state_lgd_code, state_name FROM public.state_master WHERE is_active ORDER BY state_name
    ''')).mappings()]


@router.get('/me/summary', response_model=DistrictSummary)
def summary(scope: Scope, service: Service, period: Period):
    return service.summary(scope, period)


@router.get('/districts')
def list_districts(nohm: CurrentNohm, db: Database, state_lgd_code: int = Query(gt=0)):
    return [dict(row) for row in db.execute(text('''
        SELECT d.district_lgd_code, d.district_name
        FROM public.district_master d
        JOIN public.state_master s ON s.state_lgd_code = d.state_lgd_code AND s.is_active
        WHERE d.state_lgd_code = :state AND d.is_active
        ORDER BY d.district_name, d.district_lgd_code
    '''), {'state': state_lgd_code}).mappings()]


@router.get('/me/supervisor-performance', response_model=list[SupervisorPerformance])
def supervisor_performance(scope: Scope, service: Service, period: Period):
    return service.supervisor_performance(scope, period)


@router.get('/me/supervisors', response_model=SupervisorPage)
def supervisors(scope: Scope, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25):
    return service.supervisors(scope, period, page, page_size)


@router.get('/me/supervisors/{supervisor_id}', response_model=SupervisorPerformance)
def supervisor_details(scope: Scope, service: Service, period: Period, supervisor_id: int = Path(gt=0)):
    return service.supervisor(scope, period, supervisor_id)


@router.get('/me/team', response_model=VolunteerPage)
@router.get('/me/volunteers', response_model=VolunteerPage)
def volunteers(
    scope: Scope, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25,
    supervisor_id: int | None = Query(default=None, gt=0), status: VolunteerStatus | None = None,
):
    return service.volunteers(scope, period, page=page, page_size=page_size, supervisor_id=supervisor_id, status=status)


@router.get('/me/volunteers/{volunteer_id}', response_model=DistrictVolunteer)
def volunteer_details(scope: Scope, service: Service, period: Period, volunteer_id: int = Path(gt=0)):
    return service.volunteer(scope, period, volunteer_id)


@router.get('/me/registrations', response_model=VolunteerPage)
def registrations(scope: Scope, service: Service, page: Page = 1, page_size: PageSize = 25, status: VolunteerStatus | None = None):
    return service.registrations(scope, page=page, page_size=page_size, status=status)


@router.get('/me/alerts')
def alerts(scope: Scope, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25):
    return service.alerts(scope, period, page=page, page_size=page_size)


@router.get('/me/verifications', response_model=RecordPage)
def verifications(
    scope: Scope, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25,
    record_type: str | None = None,
):
    return service.verifications(scope, period, page=page, page_size=page_size, record_type=record_type)


@router.get('/me/reports/{report_type}')
def report(scope: Scope, service: Service, period: Period, report_type: str):
    return service.report(scope, period, report_type)


@router.get('/me/stories')
def stories(scope: Scope, service: Service, page: Page = 1, page_size: PageSize = 12):
    return service.stories(scope, page=page, page_size=page_size)
