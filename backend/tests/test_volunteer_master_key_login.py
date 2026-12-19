"""
Tests for POST /api/auth/login — both normal PIN login and Master Key login.

All tests mock the database via FakeDb + monkeypatching repository functions.
No real DB connection is required.
"""
import pytest
from fastapi.testclient import TestClient

from app.config.settings import settings
from app.core.security import (
    decode_access_token,
    hash_pin,
    reset_all_master_key_rate_limits,
)
from app.database.session import get_db
from app.main import app
from app.auth import repository


# ── fixtures & constants ──────────────────────────────────────────────────────

VALID_PIN = "1234"
HASHED_PIN = hash_pin(VALID_PIN)
TEST_MASTER_KEY = "VolunteerMasterKey@Test2026!"

ACTIVE_VOLUNTEER = {
    "volunteer_id": 99,
    "volunteer_code": "COHV-26-0099",
    "pin_hash": HASHED_PIN,
    "status": "ACTIVE",
}
INACTIVE_VOLUNTEER = {**ACTIVE_VOLUNTEER, "volunteer_id": 100, "volunteer_code": "COHV-26-0100", "status": "PENDING"}

PROFILE = {
    "volunteer_id": 99,
    "volunteer_code": "COHV-26-0099",
    "volunteer_name": "Test Volunteer",
    "mobile_no": "9000009999",
    "email": "test@example.com",
    "department_id": 1,
    "department_name": "Public Health Department",
    "cohv_type": "Public Health Department",
    "status": "ACTIVE",
    "photo_path": None,
    "state_lgd_code": 36,
    "state_name": "Telangana",
    "district_lgd_code": 694,
    "district_name": "Nagarkurnool",
    "block_lgd_code": 5208,
    "block_name": "Bijinapally",
    "gram_panchayat_lgd_code": 9000001,
    "gram_panchayat_name": "Test GP",
    "village_lgd_code": 90000001,
    "village_name": "Test Village",
    "supervisor_id": None,
    "supervisor_name": None,
}


class FakeDb:
    def commit(self):
        pass

    def rollback(self):
        pass


@pytest.fixture(autouse=True)
def reset_rate_limits():
    """Start every test with a clean rate-limit slate."""
    reset_all_master_key_rate_limits()
    yield
    reset_all_master_key_rate_limits()


@pytest.fixture
def client(monkeypatch):
    # Patch record_attempt so it doesn't touch the DB
    monkeypatch.setattr(repository, "record_attempt", lambda *a, **kw: None)
    monkeypatch.setattr(repository, "mark_logged_in", lambda *a, **kw: None)
    monkeypatch.setattr(repository, "recent_failures", lambda *a, **kw: 0)
    monkeypatch.setattr(repository, "get_profile", lambda db, vid: PROFILE)

    app.dependency_overrides[get_db] = lambda: FakeDb()
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()


# ── 1. Normal PIN login — success ─────────────────────────────────────────────

def test_normal_pin_login_success(client, monkeypatch):
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post("/api/auth/login", json={"login": "COHV-26-0099", "pin": VALID_PIN})
    assert resp.status_code == 200
    data = resp.json()
    assert data["success"] is True
    assert "access_token" in data
    assert data["volunteer"]["volunteer_code"] == "COHV-26-0099"


# ── 2. Normal PIN login — wrong PIN ───────────────────────────────────────────

def test_normal_pin_login_wrong_pin(client, monkeypatch):
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post("/api/auth/login", json={"login": "COHV-26-0099", "pin": "0000"})
    assert resp.status_code == 401
    assert "Invalid" in resp.json()["detail"]


# ── 3. Normal PIN login — unknown volunteer ────────────────────────────────────

def test_normal_pin_login_unknown_volunteer(client, monkeypatch):
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: None)

    resp = client.post("/api/auth/login", json={"login": "COHV-99-9999", "pin": "1234"})
    assert resp.status_code == 401


# ── 4. Normal PIN login — volunteer not ACTIVE ────────────────────────────────

def test_normal_pin_login_inactive_volunteer(client, monkeypatch):
    pending_vol = {**ACTIVE_VOLUNTEER, "status": "PENDING"}
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: pending_vol)

    resp = client.post("/api/auth/login", json={"login": "COHV-26-0099", "pin": VALID_PIN})
    assert resp.status_code == 403
    assert "approval" in resp.json()["detail"].lower()


# ── 5. Master Key login — success ─────────────────────────────────────────────

def test_master_key_login_success(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", TEST_MASTER_KEY)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post(
        "/api/auth/login",
        json={"login": "COHV-26-0099", "pin": TEST_MASTER_KEY, "use_master_key": True},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["success"] is True
    assert "access_token" in data
    assert data["volunteer"]["volunteer_code"] == "COHV-26-0099"


# ── 6. Master Key login — wrong key ───────────────────────────────────────────

def test_master_key_login_wrong_key(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", TEST_MASTER_KEY)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post(
        "/api/auth/login",
        json={"login": "COHV-26-0099", "pin": "WrongKey!", "use_master_key": True},
    )
    assert resp.status_code == 401
    assert "Invalid" in resp.json()["detail"]


# ── 7. Master Key login — MASTER_KEY not configured ───────────────────────────

def test_master_key_login_not_configured(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", None)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post(
        "/api/auth/login",
        json={"login": "COHV-26-0099", "pin": TEST_MASTER_KEY, "use_master_key": True},
    )
    assert resp.status_code == 401


# ── 8. Master Key login — volunteer does not exist ────────────────────────────

def test_master_key_login_volunteer_not_found(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", TEST_MASTER_KEY)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: None)

    resp = client.post(
        "/api/auth/login",
        json={"login": "COHV-99-9999", "pin": TEST_MASTER_KEY, "use_master_key": True},
    )
    assert resp.status_code == 401


# ── 9. Master Key login — volunteer not ACTIVE ────────────────────────────────

def test_master_key_login_inactive_volunteer(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", TEST_MASTER_KEY)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: INACTIVE_VOLUNTEER.copy())

    resp = client.post(
        "/api/auth/login",
        json={"login": "COHV-26-0100", "pin": TEST_MASTER_KEY, "use_master_key": True},
    )
    assert resp.status_code == 403
    assert "approval" in resp.json()["detail"].lower()


# ── 10. Master Key login — rate limiting ──────────────────────────────────────

def test_master_key_login_rate_limited(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", TEST_MASTER_KEY)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    # 5 wrong-key attempts
    for _ in range(5):
        r = client.post(
            "/api/auth/login",
            json={"login": "COHV-26-0099", "pin": "BadKey!", "use_master_key": True},
        )
        assert r.status_code == 401

    # 6th attempt — even the correct key should be blocked
    blocked = client.post(
        "/api/auth/login",
        json={"login": "COHV-26-0099", "pin": TEST_MASTER_KEY, "use_master_key": True},
    )
    assert blocked.status_code == 429
    assert "15 minutes" in blocked.json()["detail"]


# ── 11. JWT claims are correct for Master Key login ───────────────────────────

def test_master_key_login_jwt_claims(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", TEST_MASTER_KEY)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post(
        "/api/auth/login",
        json={"login": "COHV-26-0099", "pin": TEST_MASTER_KEY, "use_master_key": True},
    )
    assert resp.status_code == 200
    token = resp.json()["access_token"]
    claims = decode_access_token(token)

    assert claims is not None
    assert claims["sub"] == "99"
    assert claims["code"] == "COHV-26-0099"
    assert claims["role"] == "COHV"   # same as normal volunteer token
    assert "jti" in claims
    assert "exp" in claims


# ── 12. Backward compatibility — use_master_key omitted defaults to False ──────

def test_backward_compat_use_master_key_omitted(client, monkeypatch):
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post("/api/auth/login", json={"login": "COHV-26-0099", "pin": VALID_PIN})
    assert resp.status_code == 200
    assert "access_token" in resp.json()


# ── 13. Master Key login — mobile number as identifier ────────────────────────

def test_master_key_login_with_mobile_number(client, monkeypatch):
    monkeypatch.setattr(settings, "MASTER_KEY", TEST_MASTER_KEY)
    monkeypatch.setattr(repository, "find_for_login", lambda db, login: ACTIVE_VOLUNTEER.copy())

    resp = client.post(
        "/api/auth/login",
        json={"login": "9000009999", "pin": TEST_MASTER_KEY, "use_master_key": True},
    )
    assert resp.status_code == 200
    assert resp.json()["volunteer"]["volunteer_code"] == "COHV-26-0099"
