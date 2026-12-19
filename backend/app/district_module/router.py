from datetime import date
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Path, Query, Response

from app.auth.district import get_current_district
from app.district_module.service import DistrictService, get_district_service
from app.district_module.schemas import (
    DistrictPeriod, DistrictProfile, DistrictSummary, DistrictVolunteer,
    RecordPage, SupervisorPage, SupervisorPerformance, VolunteerPage,
)

def private_response(response: Response):
    response.headers['Cache-Control'] = 'private, no-store'


router = APIRouter(prefix='/api/district', tags=['District Nodal'], dependencies=[Depends(private_response)])
CurrentDistrict = Annotated[DistrictProfile, Depends(get_current_district)]
Service = Annotated[DistrictService, Depends(get_district_service)]
def get_period(from_date: date | None = None, to_date: date | None = None) -> DistrictPeriod:
    if from_date and to_date and from_date > to_date:
        raise HTTPException(422, 'From date cannot be after To date.')
    return DistrictPeriod(from_date=from_date, to_date=to_date)


Period = Annotated[DistrictPeriod, Depends(get_period)]
Page = Annotated[int, Query(ge=1, le=1_000_000)]
PageSize = Annotated[int, Query(ge=1, le=100)]
VolunteerStatus = Literal['PENDING', 'ACTIVE', 'INACTIVE', 'SUSPENDED', 'REJECTED']


@router.get('/me', response_model=DistrictProfile)
def my_profile(district: CurrentDistrict):
    """Current account and district; district scope is read from the account, never supplied by the client."""
    return district


@router.get('/me/summary', response_model=DistrictSummary)
def district_summary(district: CurrentDistrict, service: Service, period: Period):
    """Supervisor dashboard KPIs for all departments in the signed-in district."""
    return service.summary(district, period)


@router.get('/me/supervisor-performance', response_model=list[SupervisorPerformance])
def supervisor_performance(district: CurrentDistrict, service: Service, period: Period):
    """Extra graph: one row per district supervisor with team size and six activity metrics.

    Inactive supervisors and supervisors with no volunteers/activity are included.
    Date filters apply to activity; team sizes reflect current registrations.
    """
    return service.supervisor_performance(district, period)


@router.get('/me/supervisors', response_model=SupervisorPage)
def list_supervisors(district: CurrentDistrict, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25):
    return service.supervisors(district, period, page, page_size)


@router.get('/me/supervisors/{supervisor_id}', response_model=SupervisorPerformance)
def supervisor_details(district: CurrentDistrict, service: Service, period: Period, supervisor_id: int = Path(gt=0)):
    return service.supervisor(district, period, supervisor_id)


@router.get('/me/team', response_model=VolunteerPage)
@router.get('/me/volunteers', response_model=VolunteerPage)
def list_volunteers(
    district: CurrentDistrict, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25,
    supervisor_id: int | None = Query(default=None, gt=0), status: VolunteerStatus | None = None,
):
    """District volunteers for the list/map; optionally filter to a supervisor in this district."""
    return service.volunteers(district, period, page=page, page_size=page_size, supervisor_id=supervisor_id, status=status)


@router.get('/me/volunteers/{volunteer_id}', response_model=DistrictVolunteer)
def volunteer_details(district: CurrentDistrict, service: Service, period: Period, volunteer_id: int = Path(gt=0)):
    return service.volunteer(district, period, volunteer_id)


@router.get('/me/registrations', response_model=VolunteerPage)
def registrations(district: CurrentDistrict, service: Service, page: Page = 1, page_size: PageSize = 25, status: VolunteerStatus | None = None):
    """District registration queue, with the same volunteer statuses as the supervisor portal."""
    return service.registrations(district, page=page, page_size=page_size, status=status)


@router.get('/me/alerts')
def alerts(district: CurrentDistrict, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25):
    return service.alerts(district, period, page=page, page_size=page_size)


@router.get('/me/verifications', response_model=RecordPage)
def verifications(
    district: CurrentDistrict, service: Service, period: Period, page: Page = 1, page_size: PageSize = 25,
    record_type: str | None = None,
):
    return service.verifications(district, period, page=page, page_size=page_size, record_type=record_type)


@router.get('/me/reports/{report_type}')
def module_report(district: CurrentDistrict, service: Service, period: Period, report_type: str):
    """Reuse the COHV report formats with a district-authorized volunteer set."""
    return service.report(district, period, report_type)


@router.get('/me/stories')
def district_stories(district: CurrentDistrict, service: Service, page: Page = 1, page_size: PageSize = 12):
    """Success-story feed limited to volunteers in this account's district."""
    return service.stories(district, page=page, page_size=page_size)
