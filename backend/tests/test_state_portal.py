import pytest
from fastapi import HTTPException
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

from app.auth.state_service import account_profile
from app.district_module import repository
from app.district_module.schemas import DistrictProfile
from app.state_module.schemas import StateProfile


@pytest.fixture
def geography_db():
    engine = create_engine("sqlite://")
    with engine.connect() as connection:
        connection.execute(text("ATTACH DATABASE ':memory:' AS public"))
        connection.execute(text("""
            CREATE TABLE public.volunteer_registration (
                volunteer_id INTEGER PRIMARY KEY,
                state_lgd_code INTEGER NOT NULL,
                district_lgd_code INTEGER NOT NULL
            )
        """))
        connection.execute(text("""
            INSERT INTO public.volunteer_registration VALUES
                (1, 10, 100), (2, 10, 200), (3, 11, 300)
        """))
        with Session(connection) as db:
            yield db
    engine.dispose()


def test_state_scope_covers_only_volunteers_from_assigned_state(geography_db):
    state = StateProfile(
        admin_id=1, account_name="State Admin", email="state@example.org",
        role_id=3, state_lgd_code=10, state_name="Example",
    )
    district = DistrictProfile(
        admin_id=2, account_name="District Admin", email="district@example.org",
        role_id=2, state_lgd_code=10, state_name="Example",
        district_lgd_code=100, district_name="North",
    )

    assert repository.volunteer_ids(geography_db, state) == [1, 2]
    assert repository.volunteer_ids(geography_db, district) == [1]


def test_state_profile_requires_an_active_state_admin_account():
    profile = account_profile({
        "admin_id": 1, "account_name": "State Admin", "email": "state@example.org",
        "role_id": 3, "role_code": "STATE_ADMIN", "is_active": True, "role_active": True,
        "state_lgd_code": 10, "state_name": "Example", "state_active": True,
    })

    assert profile.state_lgd_code == 10
    assert profile.role_code == "STATE_ADMIN"


@pytest.mark.parametrize("changes", [
    {"role_code": "DISTRICT_ADMIN"},
    {"state_lgd_code": None},
    {"state_active": False},
    {"is_active": False},
    {"role_active": False},
])
def test_state_profile_rejects_unscoped_or_inactive_accounts(changes):
    row = {
        "admin_id": 1, "account_name": "State Admin", "email": "state@example.org",
        "role_id": 3, "role_code": "STATE_ADMIN", "is_active": True, "role_active": True,
        "state_lgd_code": 10, "state_name": "Example", "state_active": True,
    } | changes

    with pytest.raises(HTTPException) as error:
        account_profile(row)

    assert error.value.status_code == 403
