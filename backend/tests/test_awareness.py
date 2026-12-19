from fastapi.testclient import TestClient
from app.main import app
from app.auth.dependencies import get_current_volunteer_id


def test_awareness_duplicate_list_endpoint_removed():
    client = TestClient(app)
    # The duplicate GET /api/awareness-activities was removed in favor of /all and /{id}
    resp = client.get("/api/awareness-activities")
    # Should not match any GET "" route (returns 404 or 405)
    assert resp.status_code in (404, 405)


def test_get_awareness_by_id_invalid_id():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        # ID <= 0 returns 422
        resp = client.get("/api/awareness-activities/0")
        assert resp.status_code == 422

        # Non-integer returns 422
        resp = client.get("/api/awareness-activities/invalid")
        assert resp.status_code == 422
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_awareness_by_id_not_found():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        resp = client.get("/api/awareness-activities/9999999")
        assert resp.status_code == 404
        assert resp.json()["detail"]["code"] == "AWARENESS_NOT_FOUND"
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_all_awareness_activities():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    try:
        client = TestClient(app)
        resp = client.get("/api/awareness-activities/all")
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_get_awareness_topics_and_activity_types_without_auth():
    client = TestClient(app)
    resp_topics = client.get("/api/awareness-activities/topics")
    assert resp_topics.status_code == 200
    assert isinstance(resp_topics.json(), list)

    resp_types = client.get("/api/awareness-activities/activity-types")
    assert resp_types.status_code == 200
    assert isinstance(resp_types.json(), list)


def test_awareness_activity_create_schema_without_topic():
    from app.cohv_module.awareness.schemas import AwarenessActivityCreate
    payload = {
        "client_ref": "AWR-CLI-TEST-1",
        "device_id": "DEV-C0YBZ9WK",
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "department_id": 2,
        "latitude": 28.609447,
        "longitude": 77.367515,
        "gps_accuracy_m": 11,
    }
    validated = AwarenessActivityCreate.model_validate(payload)
    assert validated.awareness_activity_id == 1
    assert validated.awareness_topic_id is None
    assert validated.topic_other is None


def test_awareness_activity_create_schema_with_multiple_topics():
    from app.cohv_module.awareness.schemas import AwarenessActivityCreate
    payload = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "awareness_topic_id": [2, 5, 8],
        "latitude": 28.609447,
        "longitude": 77.367515,
        "gps_accuracy_m": 11,
    }
    validated = AwarenessActivityCreate.model_validate(payload)
    assert validated.awareness_topic_id == [2, 5, 8]


def test_awareness_activity_create_schema_coercion():
    from app.cohv_module.awareness.schemas import AwarenessActivityCreate

    # Single integer
    p1 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "awareness_topic_id": 3,
        "gps_unavailable_reason": "No signal",
    }
    v1 = AwarenessActivityCreate.model_validate(p1)
    assert v1.awareness_topic_id == [3]

    # Comma-separated string
    p2 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "awareness_topic_id": "1, 2, 4",
        "gps_unavailable_reason": "No signal",
    }
    v2 = AwarenessActivityCreate.model_validate(p2)
    assert v2.awareness_topic_id == [1, 2, 4]


def test_awareness_activity_department_coercion_and_normalization():
    from app.cohv_module.awareness.schemas import AwarenessActivityCreate, AwarenessActivityUpdate

    # Single integer
    p1 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "department_id": 2,
        "gps_unavailable_reason": "No signal",
    }
    v1 = AwarenessActivityCreate.model_validate(p1)
    assert v1.department_id == [2]

    # Comma-separated string
    p2 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "department_id": "1, 2, 3",
        "gps_unavailable_reason": "No signal",
    }
    v2 = AwarenessActivityCreate.model_validate(p2)
    assert v2.department_id == [1, 2, 3]

    # JSON array string
    p3 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "department_id": "[2, 4]",
        "gps_unavailable_reason": "No signal",
    }
    v3 = AwarenessActivityCreate.model_validate(p3)
    assert v3.department_id == [2, 4]

    # department_ids alias
    p4 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "department_ids": [1, 5],
        "gps_unavailable_reason": "No signal",
    }
    v4 = AwarenessActivityCreate.model_validate(p4)
    assert v4.department_id == [1, 5]

    # Empty list and None
    p5 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "department_id": [],
        "gps_unavailable_reason": "No signal",
    }
    v5 = AwarenessActivityCreate.model_validate(p5)
    assert v5.department_id == []

    p6 = {
        "awareness_activity_id": 1,
        "activity_date": "2026-10-27",
        "village_lgd_code": 90000004,
        "department_id": None,
        "gps_unavailable_reason": "No signal",
    }
    v6 = AwarenessActivityCreate.model_validate(p6)
    assert v6.department_id is None

    # Update schema
    u1 = AwarenessActivityUpdate.model_validate({"department_id": "1, 2"})
    assert u1.department_id == [1, 2]
    u2 = AwarenessActivityUpdate.model_validate({"department_ids": [3]})
    assert u2.department_id == [3]


def test_post_awareness_multiple_departments(monkeypatch):
    import uuid
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    try:
        ref = f"TEST-REF-{uuid.uuid4().hex[:8]}"
        payload = {
            "client_ref": ref,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-27",
            "village_lgd_code": 90000004,
            "department_id": [1, 2],
            "gps_unavailable_reason": "Test reason",
        }
        resp = client.post("/api/awareness-activities", json=payload)
        assert resp.status_code == 201, resp.text
        data = resp.json()
        assert data["department_id"] == [1, 2]
        assert "Public Health Department" in data["department_name"]
        assert "Animal Husbandry Department" in data["department_name"]

        aid = data["awareness_id"]
        # Fetch GET by id
        get_resp = client.get(f"/api/awareness-activities/{aid}")
        assert get_resp.status_code == 200
        get_data = get_resp.json()["data"]
        assert get_data["department_id"] == [1, 2]
        assert get_data["department_name"] == ["Public Health Department", "Animal Husbandry Department"]

        # Clean up created record
        from app.database.session import SessionLocal
        from sqlalchemy import text
        db = SessionLocal()
        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
        db.commit()
        db.close()
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_post_awareness_single_department_coerced():
    import uuid
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    try:
        ref = f"TEST-REF-{uuid.uuid4().hex[:8]}"
        payload = {
            "client_ref": ref,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-27",
            "village_lgd_code": 90000004,
            "department_id": 1,
            "gps_unavailable_reason": "Test reason",
        }
        resp = client.post("/api/awareness-activities", json=payload)
        assert resp.status_code == 201, resp.text
        data = resp.json()
        assert data["department_id"] == [1]
        assert data["department_name"] == ["Public Health Department"]

        aid = data["awareness_id"]
        from app.database.session import SessionLocal
        from sqlalchemy import text
        db = SessionLocal()
        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
        db.commit()
        db.close()
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_post_awareness_null_and_empty_department():
    import uuid
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    try:
        # None / null
        ref1 = f"TEST-REF-{uuid.uuid4().hex[:8]}"
        payload1 = {
            "client_ref": ref1,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-27",
            "village_lgd_code": 90000004,
            "department_id": None,
            "gps_unavailable_reason": "Test reason",
        }
        resp1 = client.post("/api/awareness-activities", json=payload1)
        assert resp1.status_code == 201, resp1.text
        aid1 = resp1.json()["awareness_id"]

        # Empty list []
        ref2 = f"TEST-REF-{uuid.uuid4().hex[:8]}"
        payload2 = {
            "client_ref": ref2,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-27",
            "village_lgd_code": 90000004,
            "department_id": [],
            "gps_unavailable_reason": "Test reason",
        }
        resp2 = client.post("/api/awareness-activities", json=payload2)
        assert resp2.status_code == 201, resp2.text
        aid2 = resp2.json()["awareness_id"]

        # Clean up
        from app.database.session import SessionLocal
        from sqlalchemy import text
        db = SessionLocal()
        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id IN (:id1, :id2)"), {"id1": aid1, "id2": aid2})
        db.commit()
        db.close()
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_post_awareness_invalid_department_id():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    try:
        payload = {
            "awareness_activity_id": 1,
            "activity_date": "2026-10-27",
            "village_lgd_code": 90000004,
            "department_id": [99999],
            "gps_unavailable_reason": "Test reason",
        }
        resp = client.post("/api/awareness-activities", json=payload)
        assert resp.status_code == 422
        assert "Department ID 99999 is invalid or inactive" in resp.text
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_put_awareness_update_and_omit_departments():
    import uuid
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    try:
        ref = f"TEST-REF-{uuid.uuid4().hex[:8]}"
        payload = {
            "client_ref": ref,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-27",
            "village_lgd_code": 90000004,
            "department_id": [1, 2],
            "gps_unavailable_reason": "Test reason",
        }
        resp = client.post("/api/awareness-activities", json=payload)
        assert resp.status_code == 201, resp.text
        aid = resp.json()["awareness_id"]

        # Update department_id to [2, 3]
        put_resp = client.put(f"/api/awareness-activities/{aid}", json={"department_id": [2, 3]})
        assert put_resp.status_code == 200, put_resp.text
        data = put_resp.json()["data"]
        assert data["department_id"] == [2, 3]
        assert data["department_name"] == ["Animal Husbandry Department", "Forest and Wildlife Department"]

        # Omit department_id in update - should remain [2, 3]
        put_resp2 = client.put(f"/api/awareness-activities/{aid}", json={"people_reached": 45})
        assert put_resp2.status_code == 200, put_resp2.text
        data2 = put_resp2.json()["data"]
        assert data2["department_id"] == [2, 3]
        assert data2["people_reached"] == 45

        # Clean up
        from app.database.session import SessionLocal
        from sqlalchemy import text
        db = SessionLocal()
        db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
        db.commit()
        db.close()
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_department_other_required_validation(monkeypatch):
    from app.master_module.lookups import awareness as repository
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    try:
        # Mock active_departments to return an 'is_other' department
        orig_active_depts = repository.active_departments
        monkeypatch.setattr(
            repository,
            "active_departments",
            lambda db, ids: [{"department_id": 99, "department_name": "Other Department", "is_other": True}],
        )

        payload = {
            "awareness_activity_id": 1,
            "activity_date": "2026-10-27",
            "village_lgd_code": 90000004,
            "department_id": [99],
            "gps_unavailable_reason": "Test reason",
        }
        resp = client.post("/api/awareness-activities", json=payload)
        assert resp.status_code == 422
        assert "department_other is required" in resp.text
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_post_multiple_topics_and_departments_and_status_transition_to_edited():
    import uuid
    from app.database.session import SessionLocal
    from sqlalchemy import text

    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    db = SessionLocal()
    aid = None
    try:
        ref = f"AWR-TEST-{uuid.uuid4().hex[:8]}"
        payload = {
            "client_ref": ref,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "people_reached": 25,
            "awareness_topic_id": [1, 2],
            "department_id": [1, 2],
            "topic_other": None,
            "department_other": None,
            "latitude": 28.609461,
            "longitude": 77.367526,
            "gps_accuracy_m": 12,
        }
        # 1. POST with multiple topic IDs and department IDs
        resp = client.post("/api/awareness-activities", json=payload)
        assert resp.status_code == 201, resp.text
        data = resp.json()
        aid = data["awareness_id"]

        assert data["verification_status"] == "SUBMITTED"
        assert data["awareness_topic_id"] == [1, 2]
        assert len(data["awareness_topic_name"]) == 2
        assert data["department_id"] == [1, 2]
        assert data["department_name"] == ["Public Health Department", "Animal Husbandry Department"]

        # 2. Database verification: check array storage directly in PostgreSQL
        row = db.execute(
            text("SELECT awareness_topic_id, department_id, verification_status FROM public.awareness_activity WHERE awareness_id = :id"),
            {"id": aid},
        ).mappings().one()
        assert row["awareness_topic_id"] == [1, 2]
        assert row["department_id"] == [1, 2]
        assert row["verification_status"] == "SUBMITTED"

        # 3. GET /all and GET /{id} verification
        get_resp = client.get(f"/api/awareness-activities/{aid}")
        assert get_resp.status_code == 200
        get_data = get_resp.json()["data"]
        assert get_data["awareness_topic_id"] == [1, 2]
        assert len(get_data["awareness_topic_name"]) == 2
        assert get_data["department_id"] == [1, 2]
        assert get_data["department_name"] == ["Public Health Department", "Animal Husbandry Department"]
        assert get_data["verification_status"] == "SUBMITTED"

        # 4. PUT updates the selected IDs and transitions status to 'EDITED'
        update_payload = {
            "people_reached": 50,
            "awareness_topic_id": [2, 3],
            "department_id": [2, 3],
        }
        put_resp = client.put(f"/api/awareness-activities/{aid}", json=update_payload)
        assert put_resp.status_code == 200, put_resp.text
        put_data = put_resp.json()["data"]

        # Returned response shows EDITED
        assert put_data["verification_status"] == "EDITED"
        assert put_data["people_reached"] == 50
        assert put_data["awareness_topic_id"] == [2, 3]
        assert put_data["department_id"] == [2, 3]
        assert "Animal Husbandry Department" in put_data["department_name"]
        assert "Forest and Wildlife Department" in put_data["department_name"]

        # 5. Fresh DB read confirms status is EDITED and arrays are updated
        fresh_db_row = db.execute(
            text("SELECT awareness_topic_id, department_id, verification_status, people_reached FROM public.awareness_activity WHERE awareness_id = :id"),
            {"id": aid},
        ).mappings().one()
        assert fresh_db_row["verification_status"] == "EDITED"
        assert fresh_db_row["awareness_topic_id"] == [2, 3]
        assert fresh_db_row["department_id"] == [2, 3]
        assert fresh_db_row["people_reached"] == 50

        # 6. Unauthorized volunteer cannot edit (COHV role isolation)
        app.dependency_overrides[get_current_volunteer_id] = lambda: 9999
        unauth_resp = client.put(f"/api/awareness-activities/{aid}", json={"people_reached": 60})
        assert unauth_resp.status_code == 403

        # 7. Volunteer cannot edit a record that is VERIFIED
        app.dependency_overrides[get_current_volunteer_id] = lambda: 23
        db.execute(
            text("UPDATE public.awareness_activity SET verification_status = 'VERIFIED' WHERE awareness_id = :id"),
            {"id": aid},
        )
        db.commit()

        verified_edit_resp = client.put(f"/api/awareness-activities/{aid}", json={"people_reached": 70})
        assert verified_edit_resp.status_code == 403
        assert "cannot be modified by volunteers" in verified_edit_resp.text
    finally:
        if aid:
            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
            db.commit()
        db.close()
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_post_awareness_invalid_topic_id():
    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    try:
        payload = {
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "awareness_topic_id": [99999],
            "gps_unavailable_reason": "Test reason",
        }
        resp = client.post("/api/awareness-activities", json=payload)
        assert resp.status_code == 422
        assert "Awareness topic ID 99999 is invalid or inactive" in resp.text
    finally:
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_multipart_form_data_repeated_keys_and_description():
    import uuid
    from app.database.session import SessionLocal
    from sqlalchemy import text

    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    db = SessionLocal()
    aid = None
    try:
        ref = f"AWR-MP-{uuid.uuid4().hex[:8]}"
        # Simulate mobile sending multipart form data with multiple departments & topics + file upload
        form_data = {
            "client_ref": ref,
            "awareness_activity_id": "1",
            "activity_date": "2026-10-28",
            "village_lgd_code": "90000004",
            "people_reached": "30",
            "gps_unavailable_reason": "Mobile test gps reason",
            "description": "Field health awareness camp conducted with community",
            "awareness_topic_id": ["1", "2"],
            "department_id": ["1", "2"],
        }
        VALID_JPEG = b"\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00\xFF\xDB\x00C\x00\xFF\xC0\x00\x0B\x08\x00\x01\x00\x01\x01\x01\x11\x00\xFF\xDA\x00\x08\x01\x01\x00\x00?\x00\xBF\xFF\xD9"
        files = {
            "photos": ("camp.jpg", VALID_JPEG, "image/jpeg")
        }
        resp = client.post("/api/awareness-activities", data=form_data, files=files)
        assert resp.status_code == 201, resp.text
        data = resp.json()
        aid = data["awareness_id"]

        assert data["description"] == "Field health awareness camp conducted with community"
        assert data["awareness_topic_id"] == [1, 2]
        assert data["department_id"] == [1, 2]
        assert len(data["department_name"]) == 2
        assert len(data["photos"]) >= 1

        # Verify directly in PostgreSQL
        db_row = db.execute(
            text("SELECT description, awareness_topic_id, department_id, verification_status FROM public.awareness_activity WHERE awareness_id = :id"),
            {"id": aid},
        ).mappings().one()
        assert db_row["description"] == "Field health awareness camp conducted with community"
        assert db_row["awareness_topic_id"] == [1, 2]
        assert db_row["department_id"] == [1, 2]

        # Verify GET returns description and arrays
        get_resp = client.get(f"/api/awareness-activities/{aid}")
        assert get_resp.status_code == 200
        get_data = get_resp.json()["data"]
        assert get_data["description"] == "Field health awareness camp conducted with community"
        assert get_data["awareness_topic_id"] == [1, 2]
        assert get_data["department_id"] == [1, 2]

        # Test PUT updating description and using bracketed keys
        put_form_data = {
            "description": "Updated awareness description from phone",
            "department_id[]": ["2", "3"],
        }
        put_resp = client.put(f"/api/awareness-activities/{aid}", data=put_form_data)
        assert put_resp.status_code == 200, put_resp.text
        put_data = put_resp.json()["data"]
        assert put_data["description"] == "Updated awareness description from phone"
        assert put_data["department_id"] == [2, 3]
        assert put_data["verification_status"] == "EDITED"

        # Fresh DB check
        fresh_row = db.execute(
            text("SELECT description, department_id, verification_status FROM public.awareness_activity WHERE awareness_id = :id"),
            {"id": aid},
        ).mappings().one()
        assert fresh_row["description"] == "Updated awareness description from phone"
        assert fresh_row["department_id"] == [2, 3]
        assert fresh_row["verification_status"] == "EDITED"
    finally:
        if aid:
            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
            db.commit()
        db.close()
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_multipart_bracketed_and_indexed_keys():
    import uuid
    from app.database.session import SessionLocal
    from sqlalchemy import text

    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    db = SessionLocal()
    aid = None
    try:
        ref = f"AWR-BR-{uuid.uuid4().hex[:8]}"
        # Simulate mobile sending bracketed & indexed keys
        form_data = {
            "client_ref": ref,
            "awareness_activity_id": "1",
            "activity_date": "2026-10-28",
            "village_lgd_code": "90000004",
            "gps_unavailable_reason": "No GPS",
            "description": "Indexed test",
            "awareness_topic_id[0]": "1",
            "awareness_topic_id[1]": "2",
            "department_id[]": ["1", "2"],
        }
        resp = client.post("/api/awareness-activities", data=form_data)
        assert resp.status_code == 201, resp.text
        data = resp.json()
        aid = data["awareness_id"]

        assert data["description"] == "Indexed test"
        assert data["awareness_topic_id"] == [1, 2]
        assert data["department_id"] == [1, 2]
    finally:
        if aid:
            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
            db.commit()
        db.close()
        app.dependency_overrides.pop(get_current_volunteer_id, None)


def test_put_with_topic_id_and_remarks_aliases():
    import uuid
    from app.database.session import SessionLocal
    from sqlalchemy import text
    from app.auth.dependencies import get_current_actor

    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    app.dependency_overrides[get_current_actor] = lambda: {"volunteer_id": 23, "role": "COHV"}
    client = TestClient(app)
    db = SessionLocal()
    aid = None
    try:
        ref = f"AWR-ALIAS-{uuid.uuid4().hex[:8]}"
        create_payload = {
            "client_ref": ref,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "gps_unavailable_reason": "No GPS",
            "remarks": "Initial remarks from mobile",
            "topic_id": [1],
            "department_id": [1],
        }
        post_resp = client.post("/api/awareness-activities", json=create_payload)
        assert post_resp.status_code == 201, post_resp.text
        data = post_resp.json()
        aid = data["awareness_id"]
        assert data["description"] == "Initial remarks from mobile"
        assert data["remarks"] == "Initial remarks from mobile"
        assert data["topic_id"] == [1]
        assert data["awareness_topic_id"] == [1]
        assert data["department_ids"] == [1]

        # Now PUT using aliases topic_id and remarks
        put_payload = {
            "topic_id": [1, 2],
            "department_ids": [2, 3],
            "remarks": "Updated via remarks alias",
        }
        put_resp = client.put(f"/api/awareness-activities/{aid}", json=put_payload)
        assert put_resp.status_code == 200, put_resp.text
        put_data = put_resp.json()["data"]

        assert put_data["topic_id"] == [1, 2]
        assert put_data["topic_ids"] == [1, 2]
        assert put_data["awareness_topic_id"] == [1, 2]
        assert put_data["department_id"] == [2, 3]
        assert put_data["department_ids"] == [2, 3]
        assert put_data["description"] == "Updated via remarks alias"
        assert put_data["remarks"] == "Updated via remarks alias"
        assert len(put_data["topic_name"]) == 2
        assert len(put_data["awareness_topic_name"]) == 2

        # Verify GET returns identical aliases for mobile pre-fill
        get_resp = client.get(f"/api/awareness-activities/{aid}")
        assert get_resp.status_code == 200, get_resp.text
        get_data = get_resp.json()["data"]
        assert get_data["topic_id"] == [1, 2]
        assert get_data["topic_ids"] == [1, 2]
        assert get_data["awareness_topic_id"] == [1, 2]
        assert get_data["department_id"] == [2, 3]
        assert get_data["department_ids"] == [2, 3]
        assert get_data["description"] == "Updated via remarks alias"
        assert get_data["remarks"] == "Updated via remarks alias"
    finally:
        if aid:
            db.execute(text("DELETE FROM public.awareness_activity WHERE awareness_id = :id"), {"id": aid})
            db.commit()
        db.close()
        app.dependency_overrides.pop(get_current_volunteer_id, None)
        app.dependency_overrides.pop(get_current_actor, None)


def test_post_comprehensive_12_scenarios():
    """Verifies all 12 scenarios requested for Awareness Activity POST API:
    1. One topic and one department.
    2. Multiple topic IDs and multiple department IDs.
    3. Empty topic and department lists.
    4. Non-empty description.
    5. Description using approved aliases.
    6. Valid activity and village IDs.
    7. Invalid IDs rejection (activity, village, topic, department).
    8. JSON payload.
    9. Multipart payload with arrays and attachments.
    10. Photo, video, document persistence.
    11. Rollback on failure.
    12. Correct response arrays and resolved master names.
    """
    import io
    import uuid
    from app.database.session import SessionLocal
    from sqlalchemy import text
    from unittest.mock import patch

    app.dependency_overrides[get_current_volunteer_id] = lambda: 23
    client = TestClient(app)
    db = SessionLocal()
    created_aids = []

    try:
        # 1 & 12: One topic and one department + resolved master names
        ref1 = f"AWR-TEST1-{uuid.uuid4().hex[:8]}"
        payload1 = {
            "client_ref": ref1,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "people_reached": 15,
            "topic_id": [1],
            "department_id": [1],
            "description": "One topic one dept",
            "gps_unavailable_reason": "No GPS",
        }
        res1 = client.post("/api/awareness-activities", json=payload1)
        assert res1.status_code == 201, res1.text
        d1 = res1.json()
        created_aids.append(d1["awareness_id"])
        assert d1["awareness_activity_name"] == "Village meetings"
        assert d1["activity_name"] == "Village meetings"
        assert d1["village_name"] == "Amrabad"
        assert d1["awareness_topic_id"] == [1]
        assert d1["topic_id"] == [1]
        assert d1["awareness_topic_name"] == ["Personal hygiene and handwashing"]
        assert d1["department_id"] == [1]
        assert d1["department_name"] == ["Public Health Department"]
        assert d1["people_reached"] == 15
        assert d1["description"] == "One topic one dept"

        # 2: Multiple topic IDs and multiple department IDs
        ref2 = f"AWR-TEST2-{uuid.uuid4().hex[:8]}"
        payload2 = {
            "client_ref": ref2,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "people_reached": 40,
            "topic_id": [1, 2],
            "department_id": [1, 2],
            "description": "Multi topics and depts",
            "latitude": "16.234500",
            "longitude": "78.456700",
        }
        res2 = client.post("/api/awareness-activities", json=payload2)
        assert res2.status_code == 201, res2.text
        d2 = res2.json()
        created_aids.append(d2["awareness_id"])
        assert d2["awareness_topic_id"] == [1, 2]
        assert d2["topic_id"] == [1, 2]
        assert len(d2["awareness_topic_name"]) == 2
        assert d2["department_id"] == [1, 2]
        assert d2["department_ids"] == [1, 2]
        assert len(d2["department_name"]) == 2

        # 3: Empty topic and department lists
        ref3 = f"AWR-TEST3-{uuid.uuid4().hex[:8]}"
        payload3 = {
            "client_ref": ref3,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "topic_id": [],
            "department_id": [],
            "description": "Empty lists",
            "gps_unavailable_reason": "No GPS",
        }
        res3 = client.post("/api/awareness-activities", json=payload3)
        assert res3.status_code == 201, res3.text
        d3 = res3.json()
        created_aids.append(d3["awareness_id"])
        assert d3["awareness_topic_id"] == []
        assert d3["topic_id"] == []
        assert d3["awareness_topic_name"] == []
        assert d3["department_id"] == []
        assert d3["department_ids"] == []
        assert d3["department_name"] == []

        # 4 & 5: Description with approved aliases (notes, activity_description, remarks)
        for alias_key in ("remarks", "notes", "activity_description"):
            ref_a = f"AWR-ALIAS-{uuid.uuid4().hex[:8]}"
            payload_a = {
                "client_ref": ref_a,
                "awareness_activity_id": 1,
                "activity_date": "2026-10-28",
                "village_lgd_code": 90000004,
                "topic_id": [1],
                alias_key: f"Text via {alias_key}",
                "gps_unavailable_reason": "No GPS",
            }
            res_a = client.post("/api/awareness-activities", json=payload_a)
            assert res_a.status_code == 201, res_a.text
            da = res_a.json()
            created_aids.append(da["awareness_id"])
            assert da["description"] == f"Text via {alias_key}"
            assert da["remarks"] == f"Text via {alias_key}"

        # Conflicting aliases should return 422
        ref_conflict = f"AWR-CONF-{uuid.uuid4().hex[:8]}"
        conflict_payload = {
            "client_ref": ref_conflict,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "topic_id": [1],
            "awareness_topic_id": [2],
            "gps_unavailable_reason": "No GPS",
        }
        res_conflict = client.post("/api/awareness-activities", json=conflict_payload)
        assert res_conflict.status_code == 422
        assert "Conflicting values" in res_conflict.text

        # Mobile plural array alongside singular legacy fallback: plural array wins cleanly
        ref_coexist = f"AWR-COEXIST-{uuid.uuid4().hex[:8]}"
        coexist_payload = {
            "client_ref": ref_coexist,
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "people_reached": 126,
            "awareness_topic_ids": [1, 2, 4],
            "awareness_topic_id": 1,
            "department_ids": [1, 3],
            "department_id": 1,
            "description": "twdhnm",
            "latitude": "28.609459",
            "longitude": "77.367533",
            "gps_accuracy_m": 11,
            "photos": [],
            "videos": [],
            "documents": ["twdhnm"],
        }
        res_coexist = client.post("/api/awareness-activities", json=coexist_payload)
        assert res_coexist.status_code == 201, res_coexist.text
        d_coexist = res_coexist.json()
        created_aids.append(d_coexist["awareness_id"])
        assert d_coexist["awareness_topic_id"] == [1, 2, 4]
        assert d_coexist["department_id"] == [1, 3]
        assert d_coexist["description"] == "twdhnm"

        # 7: Invalid IDs rejection
        # 7a. Invalid activity ID
        res_inv_act = client.post("/api/awareness-activities", json={
            "awareness_activity_id": 9999,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "gps_unavailable_reason": "No GPS",
        })
        assert res_inv_act.status_code == 422
        assert "Awareness activity is invalid" in res_inv_act.text

        # 7b. Invalid village code
        res_inv_vil = client.post("/api/awareness-activities", json={
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 999999999,
            "gps_unavailable_reason": "No GPS",
        })
        assert res_inv_vil.status_code == 422
        assert "Village is invalid" in res_inv_vil.text

        # 7c. Invalid topic ID
        res_inv_top = client.post("/api/awareness-activities", json={
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "topic_id": [9999],
            "gps_unavailable_reason": "No GPS",
        })
        assert res_inv_top.status_code == 422
        assert "Awareness topic ID 9999 is invalid" in res_inv_top.text

        # 7d. Invalid department ID
        res_inv_dep = client.post("/api/awareness-activities", json={
            "awareness_activity_id": 1,
            "activity_date": "2026-10-28",
            "village_lgd_code": 90000004,
            "department_id": [9999],
            "gps_unavailable_reason": "No GPS",
        })
        assert res_inv_dep.status_code == 422
        assert "Department ID 9999 is invalid" in res_inv_dep.text

        # 9 & 10: Multipart with arrays and photos, videos, documents persistence
        VALID_JPEG = b"\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00" + b"\x00" * 200
        VALID_MP4 = b"\x00\x00\x00\x18ftypmp42\x00\x00\x00\x00isommp42" + b"\x00" * 300
        VALID_PDF = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\ntrailer\n<<>>\n%%EOF"

        ref_multi = f"AWR-MULTI-{uuid.uuid4().hex[:8]}"
        files = [
            ("photos", ("photo1.jpg", io.BytesIO(VALID_JPEG), "image/jpeg")),
            ("videos", ("video1.mp4", io.BytesIO(VALID_MP4), "video/mp4")),
            ("documents", ("doc1.pdf", io.BytesIO(VALID_PDF), "application/pdf")),
        ]
        form = {
            "client_ref": ref_multi,
            "awareness_activity_id": "1",
            "activity_date": "2026-10-28",
            "village_lgd_code": "90000004",
            "people_reached": "30",
            "department_id[]": ["1", "2"],
            "topic_id[]": ["1", "2"],
            "description": "Complete multipart test",
            "gps_unavailable_reason": "No GPS",
        }
        res_multi = client.post("/api/awareness-activities", data=form, files=files)
        assert res_multi.status_code == 201, res_multi.text
        d_multi = res_multi.json()
        aid_multi = d_multi["awareness_id"]
        created_aids.append(aid_multi)

        assert len(d_multi["photos"]) == 1
        assert len(d_multi["videos"]) == 1
        assert len(d_multi["documents"]) == 1
        assert len(d_multi["attachments"]) == 3
        assert d_multi["photos"][0]["file_kind"] == "IMAGE"
        assert d_multi["videos"][0]["file_kind"] == "VIDEO"
        assert d_multi["documents"][0]["file_kind"] == "DOCUMENT"
        assert d_multi["photos"][0]["url"].startswith("/uploads/")

        # Verify directly in PostgreSQL!
        row = db.execute(
            text("""
                SELECT awareness_id, awareness_code, volunteer_id, awareness_activity_id,
                       activity_date, village_lgd_code, people_reached,
                       awareness_topic_id, department_id, description
                FROM public.awareness_activity
                WHERE awareness_id = :id
            """),
            {"id": aid_multi},
        ).mappings().one()

        assert row["awareness_id"] == aid_multi
        assert row["awareness_activity_id"] == 1
        assert str(row["activity_date"]) == "2026-10-28"
        assert row["village_lgd_code"] == 90000004
        assert row["people_reached"] == 30
        assert row["awareness_topic_id"] == [1, 2]
        assert row["department_id"] == [1, 2]
        assert row["description"] == "Complete multipart test"

        # Verify attachments in public.attachment
        att_rows = db.execute(
            text("""
                SELECT attachment_id, file_kind, file_name, storage_path
                FROM public.attachment
                WHERE entity_type = 'AWARENESS_ACTIVITY' AND entity_id = :id
            """),
            {"id": aid_multi},
        ).mappings().all()
        assert len(att_rows) == 3

        # 11: Transaction rollback on failure
        ref_fail = f"AWR-FAIL-{uuid.uuid4().hex[:8]}"
        files_fail = [
            ("photos", ("photo_fail.jpg", io.BytesIO(VALID_JPEG), "image/jpeg")),
        ]
        form_fail = {
            "client_ref": ref_fail,
            "awareness_activity_id": "1",
            "activity_date": "2026-10-28",
            "village_lgd_code": "90000004",
            "description": "Failure test",
            "gps_unavailable_reason": "No GPS",
        }
        with patch("app.cohv_module.events.attachments.save_files", side_effect=RuntimeError("Simulated disk error")):
            res_fail = client.post("/api/awareness-activities", data=form_fail, files=files_fail)
            assert res_fail.status_code == 500

        # Verify nothing was committed in database for ref_fail
        orphan = db.execute(
            text("SELECT awareness_id FROM public.awareness_activity WHERE client_ref = :ref"),
            {"ref": ref_fail},
        ).scalar_one_or_none()
        assert orphan is None

    finally:
        if created_aids:
            db.execute(
                text("DELETE FROM public.attachment WHERE entity_type = 'AWARENESS_ACTIVITY' AND entity_id = ANY(:ids)"),
                {"ids": created_aids},
            )
            db.execute(
                text("DELETE FROM public.awareness_activity WHERE awareness_id = ANY(:ids)"),
                {"ids": created_aids},
            )
            db.commit()
        db.close()
        app.dependency_overrides.pop(get_current_volunteer_id, None)
