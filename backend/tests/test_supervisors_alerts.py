from fastapi.testclient import TestClient
from app.main import app
from app.cohv_module.supervisors.dependencies import get_current_supervisor_id


def test_act_on_alert_with_department(monkeypatch):
    from app.cohv_module.supervisors import repository

    # Mock set_alert_status in repository
    def fake_set_alert_status(db, *, supervisor_id, alert_id, action, remarks):
        assert supervisor_id == 1
        assert alert_id == 10
        assert action == "escalate"
        assert "Animal Husbandry" in (remarks or "")
        return {
            "alert_id": 10,
            "alert_code": "ALT-010",
            "closure_status": "ESCALATED",
        }

    monkeypatch.setattr(repository, "set_alert_status", fake_set_alert_status)

    app.dependency_overrides[get_current_supervisor_id] = lambda: 1
    try:
        client = TestClient(app)
        resp = client.post(
            "/api/supervisors/me/alerts/10/action",
            json={
                "action": "escalate",
                "department": "Animal Husbandry",
            },
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["alert_id"] == 10
        assert data["closure_status"] == "ESCALATED"
        assert "escalated" in data["message"]
    finally:
        app.dependency_overrides.pop(get_current_supervisor_id, None)
