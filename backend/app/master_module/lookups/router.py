"""Master lookups shared by all portals; existing resource URLs stay compatible."""
from typing import Annotated
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.auth.dependencies import get_current_actor, get_optional_actor
from app.master_module.departments.schemas import DepartmentResponse
from app.master_module.lookups import awareness, capacity_building, sample_support, service, success_stories
from app.master_module.lookups.referrals import get_facilities
from app.master_module.lookups.schemas import PopulationSubcategoriesResponse, ReferralFacilityResponse, ReferralStream, SampleTypeResponse, TrainingMasterItem

router = APIRouter()

domain_router = APIRouter(tags=['Event Reporting'])

@domain_router.get(
    "/api/events/population-subcategories",
    response_model=PopulationSubcategoriesResponse,
    status_code=status.HTTP_200_OK,
    summary="Get population subcategories by population type ID",
)
@domain_router.get(
    "/api/events/population-subcategories/",
    response_model=PopulationSubcategoriesResponse,
    status_code=status.HTTP_200_OK,
    include_in_schema=False,
)
def get_population_subcategories(
    population_type_id: Annotated[
        int,
        Query(
            ...,
            gt=0,
            le=2147483647,
            description="The population type ID to fetch subcategories for. Must be a positive integer.",
        ),
    ],
    actor: dict = Depends(get_current_actor),
    db: Session = Depends(get_db),
):
    """Fetch active population subcategories for a given population_type_id.
    - Requires authenticated volunteer or supervisor bearer token.
    - Validates that population_type_id is a positive integer.
    - Returns 404 if population_type_id does not exist or is inactive.
    - Returns 200 with an empty list if population type has no subcategories.
    """
    return service.get_population_subcategories(db, population_type_id)

router.include_router(domain_router)


domain_router = APIRouter(tags=['Awareness Activities'])

@domain_router.get("/api/awareness-activities/activity-types")
def activity_types(db: Session = Depends(get_db)):
    return awareness.list_activity_types(db)


@domain_router.get("/api/awareness-activities/topics")
def topics(db: Session = Depends(get_db)):
    return awareness.list_topics(db)

router.include_router(domain_router)


domain_router = APIRouter(tags=['Sample Support'])

@domain_router.get("/api/sample-support/types", response_model=list[SampleTypeResponse])
def sample_types(db: Session = Depends(get_db)):
    return sample_support.list_types(db)

router.include_router(domain_router)


domain_router = APIRouter(tags=['Capacity Building'])

@domain_router.get(
    "/api/capacity-building/training-master",
    response_model=list[TrainingMasterItem],
    status_code=status.HTTP_200_OK,
    summary="Get active training master types",
)
def get_training_master(db: Session = Depends(get_db)):
    """Retrieve all active training master records sorted by sort_order."""
    return capacity_building.list_active_training_masters(db)

router.include_router(domain_router)


domain_router = APIRouter(tags=['Referrals'])

@domain_router.get(
    "/api/referrals/facilities",
    response_model=list[ReferralFacilityResponse],
    status_code=status.HTTP_200_OK,
    summary="Fetch referral facilities",
)
def fetch_facilities(
    stream: ReferralStream = Query(
        default=None,
        description="Referral stream: HUMAN, ANIMAL, ENVIRONMENT, or FOREST (optional)",
    ),
    actor: dict | None = Depends(get_optional_actor),
    db: Session = Depends(get_db),
):
    """Fetch active referral facilities from master table, optionally filtered by stream."""
    stream_str = stream.value if isinstance(stream, ReferralStream) else (str(stream) if stream else None)
    return get_facilities(
        db=db,
        stream=stream_str,
    )

router.include_router(domain_router)


domain_router = APIRouter(tags=['Success Stories'])

@domain_router.get("/api/success-stories/departments", response_model=list[DepartmentResponse])
def success_story_departments(db: Session = Depends(get_db)):
    return success_stories.list_departments(db)

router.include_router(domain_router)
