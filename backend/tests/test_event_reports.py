from fastapi.testclient import TestClient
from app.main import app
from app.auth.dependencies import get_current_volunteer_id


def test_get_event_reports_all():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        response = client.get("/api/events/all")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
    finally:
        app.dependency_overrides.clear()


def test_get_event_report_by_id_invalid_id():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        # ID <= 0 returns 422
        response = client.get("/api/events/0")
        assert response.status_code == 422

        # Non-integer returns 422
        response = client.get("/api/events/abc")
        assert response.status_code == 422
    finally:
        app.dependency_overrides.clear()


def test_get_event_report_by_id_not_found():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        response = client.get("/api/events/9999999")
        assert response.status_code == 404
        assert response.json()["detail"]["code"] == "EVENT_REPORT_NOT_FOUND"
    finally:
        app.dependency_overrides.clear()


def test_event_report_form_subcategory_fields():
    from app.cohv_module.events.schemas import EventReportForm
    data = {
        "event_type_id": 1,
        "date": "2026-10-27",
        "time": "14:30:00",
        "village_lgd_code": 90000004,
        "purpose_of_visit": "Field health check",
        "location_type": "Rural",
        "total_visits": 5,
        "population_type_id": 9,
        "subcategory_id": 3,
    }
    form = EventReportForm.model_validate(data)
    assert form.subcategory_id == 3

    # Test alias population_subcategory_id
    data_alias = {
        "event_type_id": 1,
        "date": "2026-10-27",
        "time": "14:30:00",
        "village_lgd_code": 90000004,
        "purpose_of_visit": "Field health check",
        "location_type": "Rural",
        "total_visits": 5,
        "population_type_id": 9,
        "population_subcategory_id": 4,
    }
    form_alias = EventReportForm.model_validate(data_alias)
    assert form_alias.subcategory_id == 4


def test_event_report_fetch_subcategory():
    from app.database.session import SessionLocal
    from app.cohv_module.events import repository
    db = SessionLocal()
    try:
        # Verify list_all query succeeds and returns subcategory fields
        reports = repository.list_all(db)
        assert isinstance(reports, list)
        if reports:
            first = reports[0]
            assert "subcategory_id" in first
            assert "subcategory_name" in first
    finally:
        db.close()

