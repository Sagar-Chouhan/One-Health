import pytest
from fastapi.testclient import TestClient

from app.config.settings import settings
from app.core.security import decode_access_token, hash_pin
from app.database.session import get_db
from app.main import app
from app.cohv_module.supervisors import repository


class FakeDb:
    pass


@pytest.fixture
def client():
    app.dependency_overrides[get_db] = lambda: FakeDb()
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()


VALID_PASSWORD = "ValidSupervisorPassword123"
HASHED_PASSWORD = hash_pin(VALID_PASSWORD)

SUPERVISOR_FIXTURE = {
    "supervisor_id": 42,
    "supervisor_code": "SUP-042",
    "supervisor_name": "Dr. Sarah Rao",
    "designation": "Medical Officer",
    "department_id": 1,
    "department_name": "Public Health Department",
    "email": "sarah.rao@onehealth.in",
    "password_hash": HASHED_PASSWORD,
    "is_active": True,
    "role_id": 2,
    "role_code": "SUPERVISOR",
    "state_lgd_code": 36,
    "state_name": "Telangana",
    "district_lgd_code": 694,
    "district_name": "Nagarkurnool",
    "block_lgd_code": 5208,
    "block_name": "Bijinapally",
}


def test_supervisors_by_state_and_district(client, monkeypatch):
    expected = [{
        "supervisor_id": 42,
        "supervisor_code": "SUP-042",
        "supervisor_name": "Dr. Sarah Rao",
        "designation": "Medical Officer",
        "department_id": 1,
        "department_name": "Public Health Department",
        "email": "sarah.rao@onehealth.in",
    }]
    captured = {}

    def by_location(db, *, state_lgd_code, district_lgd_code):
        captured.update(state_lgd_code=state_lgd_code, district_lgd_code=district_lgd_code)
        return expected

    monkeypatch.setattr(repository, "by_location", by_location)

    resp = client.get("/api/supervisors/by-location", params={"state_lgd_code": 36, "district_lgd_code": 694})

    assert resp.status_code == 200
    assert resp.json() == expected
    assert captured == {"state_lgd_code": 36, "district_lgd_code": 694}


# 1. Successful normal supervisor login
def test_successful_supervisor_login(client, monkeypatch):
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: SUPERVISOR_FIXTURE.copy())

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": VALID_PASSWORD,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert isinstance(data["expires_in"], int)
    sup = data["supervisor"]
    assert sup["supervisor_id"] == 42
    assert sup["supervisor_code"] == "SUP-042"
    assert sup["supervisor_name"] == "Dr. Sarah Rao"
    assert sup["designation"] == "Medical Officer"
    assert sup["department_id"] == 1
    assert sup["department_name"] == "Public Health Department"
    assert sup["email"] == "sarah.rao@onehealth.in"
    assert sup["district_name"] == "Nagarkurnool"


# 2. Failed login with incorrect password
def test_failed_supervisor_login_wrong_password(client, monkeypatch):
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: SUPERVISOR_FIXTURE.copy())

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": "WrongPassword456",
        },
    )
    assert resp.status_code == 401
    assert resp.json()["detail"] == "Incorrect e-mail or password."


# 3. Failed login with unknown email
def test_failed_supervisor_login_unknown_email(client, monkeypatch):
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: None)

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "unknown.supervisor@onehealth.in",
            "password": VALID_PASSWORD,
        },
    )
    assert resp.status_code == 401
    assert resp.json()["detail"] == "Incorrect e-mail or password."


# 4. Inactive supervisor account login blocked
def test_inactive_supervisor_account_login(client, monkeypatch):
    inactive_supervisor = SUPERVISOR_FIXTURE.copy()
    inactive_supervisor["is_active"] = False
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: inactive_supervisor)

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": VALID_PASSWORD,
        },
    )
    assert resp.status_code == 403
    assert resp.json()["detail"] == "This supervisor account is inactive."


# 5. use_master_key flag supported (False for standard login, True for Master Key login)
def test_use_master_key_false_succeeds_standard_login(client, monkeypatch):
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: SUPERVISOR_FIXTURE.copy())

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": VALID_PASSWORD,
            "use_master_key": False,
        },
    )
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_use_master_key_true_with_valid_master_key_succeeds(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", "SomeMasterKeySecret123!")
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: SUPERVISOR_FIXTURE.copy())

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": "SomeMasterKeySecret123!",
            "use_master_key": True,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert data["supervisor"]["supervisor_code"] == "SUP-042"


def test_use_master_key_true_with_invalid_master_key_fails(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", "SomeMasterKeySecret123!")
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: SUPERVISOR_FIXTURE.copy())

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": "WrongMasterKey!",
            "use_master_key": True,
        },
    )
    assert resp.status_code == 401
    assert resp.json()["detail"] == "Incorrect e-mail or Master Key."


# 6. Master Key cannot be used as password
def test_master_key_as_password_fails(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", "SomeMasterKeySecret123!")
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: SUPERVISOR_FIXTURE.copy())

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": "SomeMasterKeySecret123!",
        },
    )
    assert resp.status_code == 401
    assert resp.json()["detail"] == "Incorrect e-mail or password."


# 7. JWT claims correctness for supervisor
def test_supervisor_jwt_claims(client, monkeypatch):
    monkeypatch.setattr(repository, "find_by_email", lambda db, email: SUPERVISOR_FIXTURE.copy())

    resp = client.post(
        "/api/supervisors/login",
        json={
            "email": "sarah.rao@onehealth.in",
            "password": VALID_PASSWORD,
        },
    )
    assert resp.status_code == 200
    token = resp.json()["access_token"]
    claims = decode_access_token(token)

    assert claims is not None
    assert claims["sub"] == "42"
    assert claims["code"] == "SUP-042"
    assert claims["role"] == "SUPERVISOR"
    assert "jti" in claims
    assert "exp" in claims

