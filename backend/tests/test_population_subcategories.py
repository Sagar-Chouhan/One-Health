import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.main import app
from app.auth.dependencies import get_current_volunteer_id


@pytest.fixture
def auth_client():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def unauth_client():
    app.dependency_overrides.clear()
    with TestClient(app) as client:
        yield client


def test_population_subcategories_unauthenticated(unauth_client):
    """Calling without authentication token returns 401 Unauthorized."""
    response = unauth_client.get("/api/events/population-subcategories?population_type_id=8")
    assert response.status_code == 401
    assert "Not signed in" in response.json()["detail"]


def test_population_subcategories_missing_id(auth_client):
    """Missing population_type_id returns 422 Unprocessable Entity."""
    response = auth_client.get("/api/events/population-subcategories")
    assert response.status_code == 422


def test_population_subcategories_invalid_string_id(auth_client):
    """Non-integer population_type_id returns 422 Unprocessable Entity."""
    response = auth_client.get("/api/events/population-subcategories?population_type_id=invalid_id")
    assert response.status_code == 422


def test_population_subcategories_zero_and_negative_id(auth_client):
    """Zero or negative population_type_id returns 422 Unprocessable Entity."""
    # Zero ID
    response = auth_client.get("/api/events/population-subcategories?population_type_id=0")
    assert response.status_code == 422

    # Negative ID
    response = auth_client.get("/api/events/population-subcategories?population_type_id=-5")
    assert response.status_code == 422


def test_population_subcategories_not_found(auth_client):
    """Non-existent population_type_id returns 404 Not Found."""
    response = auth_client.get("/api/events/population-subcategories?population_type_id=99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Population type not found"


def test_population_subcategories_success_with_subcategories(auth_client):
    """Valid population type with multiple subcategories returns 200 with populated data."""
    # population_type_id 8 is Livestock (Cattle, Sheep, Goat, Other)
    response = auth_client.get("/api/events/population-subcategories?population_type_id=8")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Population subcategories fetched successfully"
    assert data["population_type_id"] == 8
    assert isinstance(data["data"], list)
    assert len(data["data"]) >= 3

    # Check item schema
    item = data["data"][0]
    assert "id" in item
    assert "name" in item
    assert "is_other" in item

    names = [sub["name"] for sub in data["data"]]
    assert "Cattle" in names
    assert "Sheep" in names
    assert "Goat" in names

    # Other flag check
    other_item = next((sub for sub in data["data"] if sub["name"] == "Other"), None)
    if other_item:
        assert other_item["is_other"] is True


def test_population_subcategories_empty_list(auth_client):
    """Valid population type with no subcategories returns 200 with an empty data array."""
    # population_type_id 1 is 'General population (20+ years)' which has no subcategories
    response = auth_client.get("/api/events/population-subcategories?population_type_id=1")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Population subcategories fetched successfully"
    assert data["population_type_id"] == 1
    assert data["data"] == []


def test_population_subcategories_inactive_population_type(auth_client):
    """Inactive population type returns 404 Not Found."""
    with patch("app.master_module.lookups.events.get_population_type_by_id") as mock_get:
        mock_get.return_value = {
            "population_type_id": 99,
            "population_type_name": "Archived Type",
            "sector_code": "animal",
            "is_active": False,
        }
        response = auth_client.get("/api/events/population-subcategories?population_type_id=99")
        assert response.status_code == 404
        assert response.json()["detail"] == "Population type not found"


def test_population_subcategories_filters_inactive_subcategories(auth_client):
    """Inactive subcategories are filtered out by repository query."""
    with patch("app.master_module.lookups.events.get_population_type_by_id") as mock_get, \
         patch("app.master_module.lookups.events.population_subcategories_for") as mock_subs:
        mock_get.return_value = {
            "population_type_id": 8,
            "population_type_name": "Livestock",
            "sector_code": "animal",
            "is_active": True,
        }
        # Simulate active vs inactive filtering
        mock_subs.return_value = [
            {"id": 1, "name": "Cattle", "is_other": False},
            {"id": 2, "name": "Sheep", "is_other": False},
        ]
        response = auth_client.get("/api/events/population-subcategories?population_type_id=8")
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 2
        assert [sub["id"] for sub in data["data"]] == [1, 2]


def test_population_subcategories_db_failure(auth_client):
    """Database failures return HTTP 500 without leaking SQL statements or credentials."""
    with patch("app.master_module.lookups.events.get_population_type_by_id") as mock_get:
        mock_get.side_effect = OperationalError("SELECT * FROM secret_table", {}, Exception("DB down"))
        response = auth_client.get("/api/events/population-subcategories?population_type_id=8")
        assert response.status_code == 500
        data = response.json()
        assert data["detail"] == "An error occurred while fetching population subcategories."
        # Confirm no leaked SQL queries or internal details
        assert "SELECT" not in str(data)
        assert "secret_table" not in str(data)
