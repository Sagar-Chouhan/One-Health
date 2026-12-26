from fastapi.testclient import TestClient
from app.main import app
from app.auth.dependencies import get_current_volunteer_id, get_current_actor


def test_get_referral_by_id_invalid_id():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        # ID <= 0 returns 422
        resp = client.get("/api/referrals/0")
        assert resp.status_code == 422

        # Non-integer returns 422
        resp = client.get("/api/referrals/abc")
        assert resp.status_code == 422
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_referral_by_id_not_found(monkeypatch):
    from app.cohv_module.referrals import service

    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        resp = client.get("/api/referrals/9999999")
        assert resp.status_code == 404
        assert resp.json()["detail"]["code"] == "REFERRAL_NOT_FOUND"
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_referral_by_id_unauthorized_user():
    # Volunteer 45 trying to access referral 19 which belongs to volunteer 23
    app.dependency_overrides[get_current_volunteer_id] = lambda: 45
    try:
        client = TestClient(app)
        resp = client.get("/api/referrals/19")
        assert resp.status_code == 403
        assert resp.json()["detail"]["code"] == "FORBIDDEN"
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_referral_by_id_success():
    # Volunteer 23 owns referral 19
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        resp = client.get("/api/referrals/19")
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert data["data"]["referral_id"] == 19
        assert data["data"]["volunteer_id"] == 23
        assert data["data"]["referral_code"] == "REF-26-0011"
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_all_referrals_records():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        resp = client.get("/api/referrals/all")
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
        assert len(data["data"]) >= 1
        assert data["data"][0]["volunteer_id"] == 23
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_referrals_duplicate_list_endpoint_removed():
    client = TestClient(app)
    # The duplicate GET /api/referrals was removed in favor of /all and /{id}
    resp = client.get("/api/referrals")
    assert resp.status_code in (404, 405)


def test_validation_error_with_file_upload_returns_422_json():
    # Verify that validation errors containing UploadFile do not crash with 500 TypeError
    client = TestClient(app)
    files = [
        ("photos", ("test.png", b"fake image bytes", "image/png")),
        ("videos", ("test.mp4", b"fake video bytes", "video/mp4")),
    ]
    # Omit required fields so validation error is triggered
    data = {
        "is_followed_up": "true",
    }
    resp = client.post("/api/referrals", data=data, files=files)
    assert resp.status_code == 422
    err_json = resp.json()
    assert "detail" in err_json
    assert isinstance(err_json["detail"], list)


def test_referral_create_schema_accepts_followup_and_videos():
    from app.cohv_module.referrals.schema import ReferralCreate
    from datetime import date
    payload = {
        "volunteer_id": 23,
        "village_lgd_code": 100,
        "referral_stream": "HUMAN",
        "referral_facility_id": 1,
        "event_date": date.today(),
        "referral_date": date.today(),
        "reason": "Checkup",
        "gps_unavailable_reason": "No GPS",
        "is_followed_up": "true",
    }
    obj = ReferralCreate.model_validate(payload)
    assert obj.is_followed_up is True
    assert obj.videos == []


def test_referral_facilities_db_all_streams():
    client = TestClient(app)
    # Test optional / no stream returns all 27 facilities from DB
    res_all = client.get("/api/referrals/facilities")
    assert res_all.status_code == 200
    facilities = res_all.json()
    assert len(facilities) >= 27

    # Test each individual stream directly from DB
    for stream_name in ["HUMAN", "ANIMAL", "ENVIRONMENT", "FOREST", "environment", "forest"]:
        res = client.get(f"/api/referrals/facilities?stream={stream_name}")
        assert res.status_code == 200
        stream_facs = res.json()
        assert len(stream_facs) > 0
        for f in stream_facs:
            assert f["referral_stream"] == stream_name.upper()
            assert "referral_facility_id" in f
            assert "referral_facility_name" in f


def test_referral_create_schema_accepts_environment_and_forest():
    from app.cohv_module.referrals.schema import ReferralCreate
    from datetime import date

    for stream in ["ENVIRONMENT", "FOREST", "environment", "forest"]:
        payload = {
            "referral_stream": stream,
            "referral_facility_id": 15,
            "event_date": date.today(),
            "referral_date": date.today(),
            "reason_for_referral": "Environmental surveillance escalation",
        }
        obj = ReferralCreate.model_validate(payload)
        assert obj.referral_stream == stream.upper()
        assert obj.reason == "Environmental surveillance escalation"
        assert obj.gps_unavailable_reason == "Web portal submission"


def test_put_referral_unauthorized():
    client = TestClient(app)
    resp = client.put("/api/referrals/19", json={"reason": "Updated reason"})
    assert resp.status_code == 401


def test_put_referral_forbidden_wrong_volunteer():
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 999}
    try:
        client = TestClient(app)
        resp = client.put("/api/referrals/19", json={"reason": "Hacking someone else referral"})
        assert resp.status_code == 403
        assert resp.json()["detail"]["code"] == "FORBIDDEN"
    finally:
        app.dependency_overrides.pop(get_current_actor, None)


def test_put_referral_success_owner():
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        resp = client.put(
            "/api/referrals/19",
            json={
                "reason": "Updated diagnosis following lab result",
                "is_followed_up": True,
            },
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert data["data"]["reason"] == "Updated diagnosis following lab result"
        assert data["data"]["is_followed_up"] is True
        assert data["data"]["followed_up_at"] is not None
    finally:
        app.dependency_overrides.pop(get_current_actor, None)


def test_put_referral_invalid_dates():
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        resp = client.put(
            "/api/referrals/19",
            json={
                "event_date": "2026-10-25",
                "referral_date": "2026-10-20",
            },
        )
        assert resp.status_code == 422
        assert resp.json()["detail"]["code"] == "INVALID_DATES"
    finally:
        app.dependency_overrides.pop(get_current_actor, None)


def test_post_referral_authority_mismatch():
    from app.auth.dependencies import get_optional_actor
    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        payload = {
            "volunteer_id": 999,
            "referral_stream": "HUMAN",
            "referral_facility_id": 1,
            "event_date": "2026-10-27",
            "referral_date": "2026-10-27",
            "reason": "Test",
        }
        resp = client.post("/api/referrals", json=payload)
        assert resp.status_code == 403
        assert resp.json()["detail"]["code"] == "FORBIDDEN"
    finally:
        app.dependency_overrides.pop(get_optional_actor, None)


def test_get_all_referrals_authority_mismatch():
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        resp = client.get("/api/referrals/all?volunteer_id=999")
        assert resp.status_code == 403
        assert resp.json()["detail"]["code"] == "FORBIDDEN"
    finally:
        app.dependency_overrides.pop(get_current_actor, None)

def test_post_referral_saves_description_and_sets_submitted():
    from datetime import date
    from app.auth.dependencies import get_optional_actor, get_current_actor

    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        payload = {
            "volunteer_id": 23,
            "referral_stream": "HUMAN",
            "referral_facility_id": 1,
            "event_date": str(date.today()),
            "referral_date": str(date.today()),
            "reason": "High fever and persistent cough",
            "referral_institution_name": "District Hospital",
            "description": "Patient exhibits acute respiratory symptoms and requires hospital checkup.",
            "verification_status": "VERIFIED",  # Client cannot override status on creation
        }
        resp = client.post("/api/referrals", json=payload)
        assert resp.status_code == 201
        data = resp.json()
        assert data["verification_status"] == "SUBMITTED"
        assert data["referral_institution_name"] == "District Hospital"
        assert data["description"] == "Patient exhibits acute respiratory symptoms and requires hospital checkup."
        ref_id = data["referral_id"]

        # Verify via GET detail
        resp_get = client.get(f"/api/referrals/{ref_id}")
        assert resp_get.status_code == 200
        get_data = resp_get.json()["data"]
        assert get_data["verification_status"] == "SUBMITTED"
        assert get_data["referral_institution_name"] == "District Hospital"
        assert get_data["description"] == "Patient exhibits acute respiratory symptoms and requires hospital checkup."

        # Verify via GET list /all
        resp_all = client.get("/api/referrals/all")
        assert resp_all.status_code == 200
        items = resp_all.json()["data"]
        matched = [i for i in items if i["referral_id"] == ref_id]
        assert len(matched) == 1
        assert matched[0]["verification_status"] == "SUBMITTED"
        assert matched[0]["referral_institution_name"] == "District Hospital"
        assert matched[0]["description"] == "Patient exhibits acute respiratory symptoms and requires hospital checkup."
    finally:
        app.dependency_overrides.pop(get_optional_actor, None)
        app.dependency_overrides.pop(get_current_actor, None)


def test_put_referral_updates_description_and_sets_edited():
    from datetime import date
    from app.auth.dependencies import get_optional_actor, get_current_actor

    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        # Create a referral first
        post_payload = {
            "volunteer_id": 23,
            "referral_stream": "HUMAN",
            "referral_facility_id": 1,
            "event_date": str(date.today()),
            "referral_date": str(date.today()),
            "reason": "Initial checkup",
            "description": "Initial description before edit",
        }
        res_post = client.post("/api/referrals", json=post_payload)
        assert res_post.status_code == 201
        ref_id = res_post.json()["referral_id"]
        assert res_post.json()["verification_status"] == "SUBMITTED"

        # Update the referral: modify description and verify status becomes EDITED
        put_payload = {
            "description": "Updated description after physician assessment",
            "reason": "Confirmed severe case",
            "referral_institution_name": "Community Health Centre",
        }
        res_put = client.put(f"/api/referrals/{ref_id}", json=put_payload)
        assert res_put.status_code == 200
        put_data = res_put.json()["data"]
        assert put_data["referral_id"] == ref_id
        assert put_data["verification_status"] == "EDITED"
        assert put_data["description"] == "Updated description after physician assessment"
        assert put_data["reason"] == "Confirmed severe case"
        assert put_data["referral_institution_name"] == "Community Health Centre"

        # Verify via GET detail
        res_get = client.get(f"/api/referrals/{ref_id}")
        assert res_get.status_code == 200
        get_data = res_get.json()["data"]
        assert get_data["verification_status"] == "EDITED"
        assert get_data["description"] == "Updated description after physician assessment"
        assert get_data["referral_institution_name"] == "Community Health Centre"
    finally:
        app.dependency_overrides.pop(get_optional_actor, None)
        app.dependency_overrides.pop(get_current_actor, None)


def test_put_referral_preserves_description_when_omitted():
    from datetime import date
    from app.auth.dependencies import get_optional_actor, get_current_actor

    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        # Create a referral
        post_payload = {
            "volunteer_id": 23,
            "referral_stream": "HUMAN",
            "referral_facility_id": 1,
            "event_date": str(date.today()),
            "referral_date": str(date.today()),
            "reason": "Initial reason",
            "description": "Keep this description unchanged",
            "referral_institution_name": "Primary Health Centre",
        }
        res_post = client.post("/api/referrals", json=post_payload)
        assert res_post.status_code == 201
        ref_id = res_post.json()["referral_id"]

        # Update only reason, omit description entirely
        res_put = client.put(f"/api/referrals/{ref_id}", json={"reason": "Updated reason without description"})
        assert res_put.status_code == 200
        put_data = res_put.json()["data"]
        assert put_data["verification_status"] == "EDITED"
        assert put_data["reason"] == "Updated reason without description"
        assert put_data["description"] == "Keep this description unchanged"
        assert put_data["referral_institution_name"] == "Primary Health Centre"

        url = f"/api/referrals/{ref_id}"
        updated = client.put(url, files={"referral_institution_name": (None, "District Clinic")})
        assert updated.status_code == 200
        assert updated.json()["data"]["referral_institution_name"] == "District Clinic"
        cleared = client.put(url, json={"referral_institution_name": None})
        assert cleared.status_code == 200
        assert cleared.json()["data"]["referral_institution_name"] is None
    finally:
        app.dependency_overrides.pop(get_optional_actor, None)
        app.dependency_overrides.pop(get_current_actor, None)


def test_put_referral_client_cannot_override_workflow_status():
    from datetime import date
    from app.auth.dependencies import get_optional_actor, get_current_actor

    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        # Create a referral
        post_payload = {
            "volunteer_id": 23,
            "referral_stream": "HUMAN",
            "referral_facility_id": 1,
            "event_date": str(date.today()),
            "referral_date": str(date.today()),
            "reason": "Test workflow lock",
            "description": "Status lock check",
        }
        res_post = client.post("/api/referrals", json=post_payload)
        ref_id = res_post.json()["referral_id"]

        # Volunteer attempts to force verification_status = "SUBMITTED" on edit
        res_put = client.put(f"/api/referrals/{ref_id}", json={
            "reason": "Edited reason",
            "verification_status": "SUBMITTED",
        })
        assert res_put.status_code == 200
        # Workflow transitions to EDITED regardless of client-supplied SUBMITTED
        assert res_put.json()["data"]["verification_status"] == "EDITED"

        # Volunteer attempts to force verification_status = "VERIFIED" on edit -> 403 Forbidden
        res_forbidden = client.put(f"/api/referrals/{ref_id}", json={
            "reason": "Attempting supervisor status",
            "verification_status": "VERIFIED",
        })
        assert res_forbidden.status_code == 403
        assert res_forbidden.json()["detail"]["code"] == "FORBIDDEN"
    finally:
        app.dependency_overrides.pop(get_optional_actor, None)
        app.dependency_overrides.pop(get_current_actor, None)


def test_put_referral_invalid_id_returns_404():
    from app.auth.dependencies import get_current_actor

    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        res = client.put("/api/referrals/9999999", json={"description": "Non-existent referral"})
        assert res.status_code == 404
        assert res.json()["detail"]["code"] == "REFERRAL_NOT_FOUND"
    finally:
        app.dependency_overrides.pop(get_current_actor, None)


def test_put_referral_supervisor_approval_workflow():
    from datetime import date
    from app.auth.dependencies import get_optional_actor, get_current_actor

    # 1. Create a referral as volunteer 23
    app.dependency_overrides[get_optional_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    app.dependency_overrides[get_current_actor] = lambda: {"role": "COHV", "volunteer_id": 23}
    try:
        client = TestClient(app)
        post_payload = {
            "volunteer_id": 23,
            "referral_stream": "HUMAN",
            "referral_facility_id": 1,
            "event_date": str(date.today()),
            "referral_date": str(date.today()),
            "reason": "Ready for supervisor verification",
            "description": "Clinical referral awaiting review",
        }
        res_post = client.post("/api/referrals", json=post_payload)
        ref_id = res_post.json()["referral_id"]
    finally:
        app.dependency_overrides.pop(get_optional_actor, None)
        app.dependency_overrides.pop(get_current_actor, None)

    # 2. Update as Admin or Supervisor in jurisdiction with VERIFIED
    app.dependency_overrides[get_current_actor] = lambda: {"role": "ADMIN", "user_id": 1}
    try:
        client = TestClient(app)
        res_sup = client.put(f"/api/referrals/{ref_id}", json={
            "verification_status": "VERIFIED",
        })
        assert res_sup.status_code == 200
        assert res_sup.json()["data"]["verification_status"] == "VERIFIED"
    finally:
        app.dependency_overrides.pop(get_current_actor, None)
