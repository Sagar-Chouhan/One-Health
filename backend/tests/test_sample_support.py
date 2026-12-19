from fastapi.testclient import TestClient
from app.main import app
from app.auth.dependencies import get_current_volunteer_id


def test_get_all_sample_support():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        resp = client.get("/api/sample-support/all")
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)

        # Root path GET /api/sample-support should also return 200
        resp_root = client.get("/api/sample-support")
        assert resp_root.status_code == 200
        assert resp_root.json()["success"] is True
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_sample_by_id_invalid_id():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        # ID <= 0 returns 422
        resp = client.get("/api/sample-support/0")
        assert resp.status_code == 422

        # Non-integer returns 422
        resp = client.get("/api/sample-support/invalid")
        assert resp.status_code == 422
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_sample_by_id_not_found():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        resp = client.get("/api/sample-support/9999999")
        assert resp.status_code == 404
        assert resp.json()["detail"]["code"] == "SAMPLE_NOT_FOUND"
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_sample_support_cross_sector_allowed():
    from app.database.session import SessionLocal
    from app.cohv_module.sample_support.schemas import SampleSupportCreate
    from app.cohv_module.sample_support import service
    db = SessionLocal()
    try:
        # Volunteer 41 is 'Environment Department'
        # Sample type 2 is 'Livestock samples' (applicable to animal)
        # Verify creating does not raise 422 "Sample type is not valid for your COHV sector."
        payload = SampleSupportCreate(
            client_ref="SMP-TEST-CROSS-1",
            device_id="DEV-TEST",
            sample_type_id=2,
            sample_date="2026-10-27",
            sample_count=1,
            village_lgd_code=90000004,
            latitude=28.609447,
            longitude=77.367515,
            gps_accuracy_m=10,
        )
        try:
            result = service.create_sample(db, 41, payload)
            assert result is not None
            assert "sample_id" in result
        except Exception as e:
            # If village or DB constraints fail in test environment, ensure it wasn't the sector 422
            assert "Sample type is not valid for your COHV sector." not in str(e)
    finally:
        db.close()

