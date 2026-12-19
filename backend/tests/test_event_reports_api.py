from datetime import date
from unittest.mock import MagicMock, patch
import pytest
from fastapi import HTTPException

from app.cohv_module.events import router, service, repository


def test_day_api_success_with_single_event_type():
    mock_db = MagicMock()
    sample_record = {
        "event_report_id": 1,
        "event_report_code": "VISIT-0001",
        "volunteer_id": 10,
        "volunteer_name": "Volunteer One",
        "village_lgd_code": 1001,
        "village_name": "Test Village",
        "state_lgd_code": 1,
        "district_lgd_code": 10,
        "block_lgd_code": 100,
        "event_type_id": [5],
        "event_type_name": "Fever with Rash",
        "event_type_names": ["Fever with Rash"],
        "event_type_other": None,
        "population_type_id": 1,
        "population_type_name": "General",
        "population_other": None,
        "subcategory_id": None,
        "subcategory_name": None,
        "sector_code": "human",
        "event_date": date(2026, 11, 5),
        "event_time": "10:00:00",
        "is_out_of_area": False,
        "purpose_of_visit": "Routine Surveillance",
        "location_type": "RURAL",
        "total_visits": 3,
        "description": "Observed fever cases",
        "observations": "Mild symptoms",
        "action_taken": "Advised clinic visit",
        "referral_generated": True,
        "alert_generated": False,
        "follow_up_required": True,
        "latitude": None,
        "longitude": None,
        "gps_accuracy_m": None,
        "gps_unavailable_reason": None,
        "captured_at": "2026-11-05T10:00:00",
        "verification_status": "SUBMITTED",
        "created_at": "2026-11-05T10:05:00",
        "attachments": [],
    }

    with patch.object(repository, "get_event_type_names_by_ids") as mock_et_names, \
         patch.object(repository, "get_event_reports_report") as mock_get_reports:
        mock_et_names.return_value = [{"event_type_id": 5, "event_type_name": "Fever with Rash", "is_active": True}]
        mock_get_reports.return_value = [sample_record]

        res = router.get_day_event_report(
            date=date(2026, 11, 5),
            event_type_id=["5"],
            volunteer_id=None,
            actor=None,
            db=mock_db,
        )
        assert res["success"] is True
        assert res["event_type_id"] == [5]
        assert res["event_type_names"] == ["Fever with Rash"]
        assert res["date"] == "2026-11-05"
        assert res["count"] == 1
        assert res["summary"]["total_events"] == 1
        assert res["summary"]["total_visits"] == 3
        assert res["summary"]["referrals_generated"] == 1
        assert len(res["data"]) == 1
        assert res["data"][0]["event_report_code"] == "VISIT-0001"
        assert res["data"][0]["event_type_id"] == [5]

        mock_get_reports.assert_called_once()
        call_kwargs = mock_get_reports.call_args.kwargs
        assert call_kwargs["event_type_ids"] == [5]
        assert call_kwargs["date_exact"] == date(2026, 11, 5)


def test_weekly_api_7_day_period_calculation():
    mock_db = MagicMock()
    with patch.object(repository, "get_event_type_names_by_ids") as mock_et_names, \
         patch.object(repository, "get_event_reports_report") as mock_get_reports:
        mock_et_names.return_value = [{"event_type_id": 5, "event_type_name": "Fever with Rash", "is_active": True}]
        mock_get_reports.return_value = []

        res = router.get_weekly_event_report(
            week_start=date(2026, 11, 2),
            event_type_id=["5"],
            volunteer_id=None,
            actor=None,
            db=mock_db,
        )
        assert res["success"] is True
        assert res["event_type_id"] == [5]
        assert res["week_start"] == "2026-11-02"
        assert res["week_end"] == "2026-11-08"
        assert res["count"] == 0

        # Verify repository was called with week_start and week_end = week_start + 6 days
        mock_get_reports.assert_called_once()
        call_kwargs = mock_get_reports.call_args.kwargs
        assert call_kwargs["event_type_ids"] == [5]
        assert call_kwargs["from_date"] == date(2026, 11, 2)
        assert call_kwargs["to_date"] == date(2026, 11, 8)


def test_date_range_api_multiple_event_type_ids():
    mock_db = MagicMock()
    with patch.object(repository, "get_event_type_names_by_ids") as mock_et_names, \
         patch.object(repository, "get_event_reports_report") as mock_get_reports:
        mock_et_names.return_value = [
            {"event_type_id": 5, "event_type_name": "Event Five", "is_active": True},
            {"event_type_id": 6, "event_type_name": "Event Six", "is_active": True},
        ]
        mock_get_reports.return_value = []

        res = router.get_range_event_report(
            from_date=date(2026, 11, 1),
            to_date=date(2026, 11, 5),
            event_type_id=["5", "6"],
            volunteer_id=None,
            actor=None,
            db=mock_db,
        )
        assert res["success"] is True
        assert res["event_type_id"] == [5, 6]
        assert res["event_type_names"] == ["Event Five", "Event Six"]
        assert res["from_date"] == "2026-11-01"
        assert res["to_date"] == "2026-11-05"
        assert res["count"] == 0

        mock_get_reports.assert_called_once()
        call_kwargs = mock_get_reports.call_args.kwargs
        assert call_kwargs["event_type_ids"] == [5, 6]
        assert call_kwargs["from_date"] == date(2026, 11, 1)
        assert call_kwargs["to_date"] == date(2026, 11, 5)


def test_validation_range_api_from_greater_than_to():
    mock_db = MagicMock()
    with pytest.raises(HTTPException) as exc_info:
        router.get_range_event_report(
            from_date=date(2026, 11, 10),
            to_date=date(2026, 11, 5),
            event_type_id=None,
            volunteer_id=None,
            actor=None,
            db=mock_db,
        )
    assert exc_info.value.status_code == 422
    assert "from_date cannot be greater than to_date" in exc_info.value.detail


def test_validation_day_api_invalid_event_type_id_non_numeric():
    mock_db = MagicMock()
    with pytest.raises(HTTPException) as exc_info:
        router.get_day_event_report(
            date=date(2026, 11, 5),
            event_type_id=["abc"],
            volunteer_id=None,
            actor=None,
            db=mock_db,
        )
    assert exc_info.value.status_code == 422
    assert "positive integer" in exc_info.value.detail.lower()


def test_validation_day_api_invalid_event_type_id_zero():
    mock_db = MagicMock()
    with pytest.raises(HTTPException) as exc_info:
        router.get_day_event_report(
            date=date(2026, 11, 5),
            event_type_id=["0"],
            volunteer_id=None,
            actor=None,
            db=mock_db,
        )
    assert exc_info.value.status_code == 422
    assert "positive integer" in exc_info.value.detail.lower()


def test_validation_non_existent_event_type_id():
    mock_db = MagicMock()
    with patch.object(repository, "get_event_type_names_by_ids") as mock_et_names:
        mock_et_names.return_value = []
        with pytest.raises(HTTPException) as exc_info:
            router.get_day_event_report(
                date=date(2026, 11, 5),
                event_type_id=["99999"],
                volunteer_id=None,
                actor=None,
                db=mock_db,
            )
        assert exc_info.value.status_code == 422
        assert "not found or inactive" in exc_info.value.detail


def test_comma_separated_event_type_id_parsing():
    mock_db = MagicMock()
    with patch.object(repository, "get_event_type_names_by_ids") as mock_et_names, \
         patch.object(repository, "get_event_reports_report") as mock_get_reports:
        mock_et_names.return_value = [
            {"event_type_id": 5, "event_type_name": "E5", "is_active": True},
            {"event_type_id": 6, "event_type_name": "E6", "is_active": True},
        ]
        mock_get_reports.return_value = []

        res = router.get_day_event_report(
            date=date(2026, 11, 5),
            event_type_id=["5,6"],
            volunteer_id=None,
            actor=None,
            db=mock_db,
        )
        assert res["event_type_id"] == [5, 6]
        assert res["event_type_names"] == ["E5", "E6"]


def test_volunteer_scoping_for_cohv():
    mock_db = MagicMock()
    with patch.object(repository, "get_event_reports_report") as mock_get_reports:
        mock_get_reports.return_value = []

        actor = {"role": "COHV", "volunteer_id": 42}
        res = router.get_day_event_report(
            date=date(2026, 11, 5),
            event_type_id=None,
            volunteer_id=None,
            actor=actor,
            db=mock_db,
        )
        assert res["success"] is True
        mock_get_reports.assert_called_once()
        assert mock_get_reports.call_args.kwargs["volunteer_id"] == 42


def test_repository_query_sql_generation():
    mock_db = MagicMock()
    mock_cursor = MagicMock()
    mock_cursor.mappings.return_value.all.return_value = []
    mock_db.execute.return_value = mock_cursor

    # 1. Single event_type_id -> ANY
    repository.get_event_reports_report(
        mock_db,
        event_type_ids=[5],
        date_exact=date(2026, 11, 5),
    )
    sql_called = str(mock_db.execute.call_args[0][0])
    params_called = mock_db.execute.call_args[0][1]
    assert ":event_type_id = ANY(e.event_type_id)" in sql_called
    assert "e.event_date = :date_exact" in sql_called
    assert params_called["event_type_id"] == 5
    assert params_called["date_exact"] == date(2026, 11, 5)

    # 2. Multiple event_type_ids -> overlap && with smallint[] cast
    repository.get_event_reports_report(
        mock_db,
        event_type_ids=[5, 6],
        from_date=date(2026, 11, 1),
        to_date=date(2026, 11, 5),
    )
    sql_called_multi = str(mock_db.execute.call_args[0][0])
    params_called_multi = mock_db.execute.call_args[0][1]
    assert "e.event_type_id && CAST(:event_type_ids AS smallint[])" in sql_called_multi
    assert "e.event_date >= :from_date" in sql_called_multi
    assert "e.event_date <= :to_date" in sql_called_multi
    assert params_called_multi["event_type_ids"] == [5, 6]
    assert params_called_multi["from_date"] == date(2026, 11, 1)
    assert params_called_multi["to_date"] == date(2026, 11, 5)

    # 3. Verify LATERAL JOIN for event_type_master exists
    assert "LEFT JOIN LATERAL (" in sql_called_multi
    assert "WHERE etm.event_type_id = ANY(e.event_type_id)" in sql_called_multi
