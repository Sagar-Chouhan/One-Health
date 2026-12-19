"""National oversight, state filters, and administrator authorization regressions."""
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import column, create_engine, table, text
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.auth.nohm import router as auth_router, get_current_nohm
from app.auth.nohm_service import NohmAuthService, account_profile, get_nohm_auth_service
from app.auth.admin_sessions import MAX_LOGIN_ATTEMPTS, token_hash
from app.common import geographic_repository as repository
from app.core.security import hash_pin
from app.database.session import get_db
from app.district_module.schemas import DistrictPeriod
from app.nohm_module.router import router
from app.nohm_module.schemas import NohmProfile
from app.nohm_module.service import NohmService


@pytest.fixture
def nohm():
    return NohmProfile(admin_id=1, account_name='National Officer', email='nohm@example.org', role_id=6)


@pytest.fixture
def db():
    engine = create_engine('sqlite://', connect_args={'check_same_thread': False}, poolclass=StaticPool)
    with engine.connect() as conn:
        conn.execute(text("ATTACH DATABASE ':memory:' AS public"))
        tables = {
            'state_master': 'state_lgd_code INTEGER, state_name TEXT, is_active BOOLEAN',
            'district_master': 'district_lgd_code INTEGER, district_name TEXT, state_lgd_code INTEGER, is_active BOOLEAN',
            'block_master': 'block_lgd_code INTEGER, block_name TEXT',
            'village_master': 'village_lgd_code INTEGER, village_name TEXT',
            'department_master': 'department_id INTEGER, department_name TEXT',
            'profession_master': 'profession_id INTEGER, profession_name TEXT',
            'role_master': 'role_id INTEGER, role_code TEXT, is_active BOOLEAN',
            'cohv_supervisor': '''supervisor_id INTEGER, supervisor_code TEXT, supervisor_name TEXT,
                designation TEXT, email TEXT, department_id INTEGER, department_name TEXT,
                state_lgd_code INTEGER, district_lgd_code INTEGER, block_lgd_code INTEGER,
                is_active BOOLEAN, role_id INTEGER''',
            'volunteer_registration': '''volunteer_id INTEGER, volunteer_code TEXT, volunteer_name TEXT,
                status TEXT, department_id INTEGER, department_name TEXT, profession_id INTEGER,
                state_lgd_code INTEGER, district_lgd_code INTEGER, block_lgd_code INTEGER,
                village_lgd_code INTEGER, reg_latitude REAL, reg_longitude REAL, supervisor_id INTEGER''',
            'alert_category_master': 'alert_category_id INTEGER, alert_category_name TEXT',
            'alert': '''alert_id INTEGER, alert_code TEXT, volunteer_id INTEGER, description TEXT,
                action_taken TEXT, closure_status TEXT, current_stage TEXT, alert_date TEXT,
                created_at TEXT, event_category TEXT, risk_level TEXT, department_id INTEGER, alert_category_id INTEGER''',
        }
        for table, columns in tables.items():
            conn.execute(text(f'CREATE TABLE public.{table} ({columns})'))
        conn.execute(text("INSERT INTO public.state_master VALUES (10, 'North', 1), (20, 'South', 1), (30, 'Inactive', 0)"))
        conn.execute(text("""INSERT INTO public.district_master VALUES
            (100, 'North District', 10, 1), (101, 'Other North District', 10, 1),
            (102, 'Empty District', 10, 1), (103, 'Inactive District', 10, 0),
            (200, 'South District', 20, 1)"""))
        conn.execute(text("INSERT INTO public.role_master VALUES (1, 'SUPERVISOR', 1)"))
        conn.execute(text("""INSERT INTO public.cohv_supervisor
            (supervisor_id, supervisor_code, supervisor_name, state_lgd_code, district_lgd_code, is_active, role_id)
            VALUES (1, 'S1', 'Alpha', 10, 100, 1, 1), (2, 'S2', 'Beta', 20, 200, 1, 1),
                   (3, 'S3', 'Zero Activity', 20, 200, 0, 1)"""))
        conn.execute(text("""INSERT INTO public.volunteer_registration
            (volunteer_id, volunteer_code, volunteer_name, status, state_lgd_code, district_lgd_code, supervisor_id)
            VALUES (1, 'V1', 'A', 'ACTIVE', 10, 100, 1), (2, 'V2', 'B', 'PENDING', 10, 101, 1),
                   (3, 'V3', 'C', 'ACTIVE', 20, 200, 2)"""))
        for table, (date_col, pk, code, _) in repository.RECORDS.items():
            extra = ', is_followed_up BOOLEAN DEFAULT 0' if table == 'referral' else ''
            if table == 'success_story':
                extra += ', title TEXT, location_text TEXT, one_health_issue TEXT, situation TEXT, action_taken TEXT, outcome TEXT'
            conn.execute(text(f'''CREATE TABLE public.{table} (
                {pk} INTEGER, {code} TEXT, volunteer_id INTEGER, {date_col} TEXT,
                verification_status TEXT {extra})'''))
            for vid in (1, 2, 3):
                conn.execute(text(f'''INSERT INTO public.{table}
                    ({pk}, {code}, volunteer_id, {date_col}, verification_status)
                    VALUES (:id, :code, :id, '2026-12-19', 'SUBMITTED')'''), {'id': vid, 'code': f'R{vid}'})
        conn.execute(text("""INSERT INTO public.alert
            (alert_id, alert_code, volunteer_id, closure_status, alert_date)
            VALUES (1, 'AL1', 1, 'OPEN', '2026-12-19'), (2, 'AL2', 3, 'OPEN', '2026-12-19')"""))
        with Session(conn) as session:
            yield session
    engine.dispose()


@pytest.fixture
def client(db, nohm):
    app = FastAPI()
    app.include_router(router)
    app.dependency_overrides[get_current_nohm] = lambda: nohm
    app.dependency_overrides[get_db] = lambda: db
    with TestClient(app) as test_client:
        yield test_client


def test_national_and_filtered_volunteer_ids(db, nohm):
    assert repository.volunteer_ids(db, nohm) == [1, 2, 3]
    assert repository.volunteer_ids(db, nohm.model_copy(update={'state_lgd_code': 10})) == [1, 2]
    with pytest.raises(ValueError):
        repository.volunteer_ids(db, SimpleNamespace(state_lgd_code=None, role_code='STATE_ADMIN'))


def test_summary_changes_from_national_to_selected_state(client):
    national = client.get('/api/nohm/me/summary')
    assert national.status_code == 200
    assert national.json()['team_total'] == 3
    assert national.json()['supervisor_total'] == 3
    assert national.json()['total_visits'] == 3
    selected = client.get('/api/nohm/me/summary?state_lgd_code=10')
    assert selected.json()['team_total'] == 2
    assert selected.json()['supervisor_total'] == 1
    assert selected.json()['total_visits'] == 2
    assert selected.headers['cache-control'] == 'private, no-store'


def test_summary_date_filter_and_empty_range(client):
    result = client.get('/api/nohm/me/summary?from_date=2026-12-20').json()
    assert result['team_total'] == 3
    assert result['total_visits'] == 0
    assert client.get('/api/nohm/me/summary?from_date=2026-12-20&to_date=2026-12-19').status_code == 422


def test_supervisors_keep_state_labels_and_zero_activity(client):
    rows = client.get('/api/nohm/me/supervisor-performance').json()
    assert {row['state_name'] for row in rows} == {'North', 'South'}
    assert len(rows) == 3
    assert rows[-1]['team_total'] == rows[-1]['total_records'] == 0
    assert client.get('/api/nohm/me/supervisors/2?state_lgd_code=10').status_code == 404


@pytest.mark.parametrize('resource', ['volunteers', 'registrations', 'team', 'verifications', 'alerts', 'stories'])
def test_lists_obey_state_scope_and_pagination(client, resource):
    response = client.get(f'/api/nohm/me/{resource}?state_lgd_code=10&page=1&page_size=1')
    assert response.status_code == 200
    result = response.json()
    assert len(result['data']) == 1
    assert result['total'] > 0
    assert result['page_size'] == 1
    assert result['data'][0]['state_name'] == 'North'
    second = client.get(f'/api/nohm/me/{resource}?state_lgd_code=20').json()
    assert all(row.get('volunteer_id', 3) == 3 for row in second['data'])


def test_volunteer_details_and_supervisor_drilldown_cannot_escape_filter(client):
    assert client.get('/api/nohm/me/volunteers/3').status_code == 200
    assert client.get('/api/nohm/me/volunteers/3?state_lgd_code=10').status_code == 404
    assert client.get('/api/nohm/me/volunteers?state_lgd_code=10&supervisor_id=2').status_code == 404
    assert client.get('/api/nohm/me/volunteers?status=PENDING').json()['total'] == 1


def test_state_options_and_invalid_filters(client):
    assert [state['state_lgd_code'] for state in client.get('/api/nohm/states').json()] == [10, 20]
    for code in (30, 999):
        assert client.get(f'/api/nohm/me/summary?state_lgd_code={code}').status_code == 404
    for code in ('0', '-1', 'invalid'):
        assert client.get(f'/api/nohm/me/summary?state_lgd_code={code}').status_code == 422
    assert client.get('/api/nohm/me/volunteers?page_size=101').status_code == 422


def test_district_options_belong_to_selected_state(client):
    options = client.get('/api/nohm/districts?state_lgd_code=10')
    assert options.status_code == 200
    assert {row['district_lgd_code'] for row in options.json()} == {100, 101, 102}
    assert [row['district_lgd_code'] for row in client.get('/api/nohm/districts?state_lgd_code=20').json()] == [200]
    assert client.get('/api/nohm/districts').status_code == 422


@pytest.mark.parametrize('query,status', [
    ('district_lgd_code=100', 422),
    ('state_lgd_code=20&district_lgd_code=100', 404),
    ('state_lgd_code=10&district_lgd_code=103', 404),
    ('state_lgd_code=10&district_lgd_code=999', 404),
    ('state_lgd_code=10&district_lgd_code=0', 422),
])
def test_invalid_district_filters_cannot_change_scope(client, query, status):
    assert client.get(f'/api/nohm/me/summary?{query}').status_code == status


def test_district_summary_and_performance_exclude_other_districts(client):
    query = 'state_lgd_code=10&district_lgd_code=100'
    result = client.get(f'/api/nohm/me/summary?{query}').json()
    assert result['team_total'] == result['total_visits'] == 1
    supervisors = client.get(f'/api/nohm/me/supervisor-performance?{query}').json()
    assert len(supervisors) == 1
    assert supervisors[0]['team_total'] == supervisors[0]['activity']['events'] == 1
    assert client.get(f'/api/nohm/me/volunteers/2?{query}').status_code == 404
    empty = client.get('/api/nohm/me/summary?state_lgd_code=10&district_lgd_code=102').json()
    assert empty['team_total'] == empty['supervisor_total'] == 0


@pytest.mark.parametrize('resource', ['volunteers', 'registrations', 'team', 'verifications', 'alerts', 'stories'])
def test_all_lists_use_both_state_and_district_filters(client, resource):
    result = client.get(f'/api/nohm/me/{resource}?state_lgd_code=10&district_lgd_code=100').json()
    assert result['total'] > 0
    assert all(row.get('volunteer_id', row.get('story_id')) == 1 for row in result['data'])


def test_report_uses_only_authorized_volunteers_and_national_metadata(db, nohm):
    builder = SimpleNamespace(REPORT_TYPES=['event'], build_scoped_report=Mock(return_value={'supervisor': {}, 'rows': []}))
    service = NohmService(db, report_builder=builder)
    result = service.report(nohm, DistrictPeriod(from_date=date(2026, 12, 1)), 'event')
    assert result['nohm']['state_name'] == 'All states / UTs'
    assert 'supervisor' not in result
    assert builder.build_scoped_report.call_args.kwargs['ids'] == [1, 2, 3]
    assert builder.build_scoped_report.call_args.kwargs['district_scope'] is None
    filtered = nohm.model_copy(update={'state_lgd_code': 20, 'state_name': 'South'})
    service.report(filtered, DistrictPeriod(), 'event')
    assert builder.build_scoped_report.call_args.kwargs['ids'] == [3]
    assert builder.build_scoped_report.call_args.kwargs['district_scope'] == (20, None)
    district = nohm.model_copy(update={'state_lgd_code': 10, 'state_name': 'North', 'district_lgd_code': 100, 'district_name': 'North District'})
    report = service.report(district, DistrictPeriod(), 'event')
    assert builder.build_scoped_report.call_args.kwargs['ids'] == [1]
    assert builder.build_scoped_report.call_args.kwargs['district_scope'] == (10, 100)
    assert report['nohm']['district_name'] == 'North District'


@pytest.mark.parametrize('changes', [
    {'role_code': 'STATE_ADMIN'}, {'role_code': 'DISTRICT_ADMIN'}, {'role_code': 'SUPER_ADMIN'},
    {'role_code': 'SUPERVISOR'}, {'is_active': False}, {'role_active': False},
])
def test_only_active_nohm_role_gets_national_access(changes):
    row = dict(admin_id=1, account_name='Officer', email='n@example.org', role_id=6,
               role_code='NOHM_ADMIN', is_active=True, role_active=True) | changes
    with pytest.raises(HTTPException) as error:
        account_profile(row)
    assert error.value.status_code == 403


@pytest.fixture
def auth_service():
    now = datetime(2026, 12, 19, tzinfo=timezone.utc)
    row = dict(admin_id=1, account_name='Officer', email='n@example.org', role_id=6,
               role_code='NOHM_ADMIN', is_active=True, role_active=True,
               password_hash=hash_pin('example-test-password'), retry_after=None, failed_attempts=0)
    accounts = Mock()
    accounts.login_account.return_value = row
    accounts.account_profile.return_value = row
    accounts.session_profile.return_value = row
    return NohmAuthService(Mock(), accounts=accounts, clock=lambda: now, token_factory=lambda: 'test-token')


def test_login_session_revocation_and_rate_limit(auth_service):
    result = auth_service.login('n@example.org', 'example-test-password')
    assert result['nohm'].role_code == 'NOHM_ADMIN'
    assert result['access_token'] == 'test-token'
    assert auth_service.accounts.create_session.call_args.args[2] == token_hash('test-token')
    assert auth_service.authenticate('test-token').admin_id == 1
    auth_service.logout(1, 'test-token')
    assert auth_service.accounts.revoke_session.call_args.args[2] == token_hash('test-token')
    auth_service.accounts.session_profile.return_value = None
    with pytest.raises(HTTPException) as error:
        auth_service.authenticate('test-token')
    assert error.value.status_code == 401
    auth_service.accounts.login_account.return_value['failed_attempts'] = MAX_LOGIN_ATTEMPTS - 1
    with pytest.raises(HTTPException):
        auth_service.login('n@example.org', 'incorrect')
    assert auth_service.accounts.record_failure.call_args.args[2] == MAX_LOGIN_ATTEMPTS
    auth_service.accounts.login_account.return_value['retry_after'] = auth_service.clock() + timedelta(minutes=1)
    with pytest.raises(HTTPException) as error:
        auth_service.login('n@example.org', 'example-test-password')
    assert error.value.status_code == 429


def test_http_login_rejects_scope_override_and_protects_endpoints(auth_service):
    app = FastAPI()
    app.include_router(auth_router)
    app.include_router(router)
    app.dependency_overrides[get_nohm_auth_service] = lambda: auth_service
    with TestClient(app) as client:
        response = client.post('/api/auth/nohm/login', json={'username': ' N@example.org ', 'password': 'example-test-password'})
        assert response.status_code == 200
        assert response.headers['cache-control'] == 'no-store'
        assert response.json()['nohm']['state_lgd_code'] is None
        auth_service.accounts.login_account.assert_called_with(auth_service.db, 'n@example.org')
        assert client.post('/api/auth/nohm/login', json={'username': 'n', 'password': 'p', 'state_lgd_code': 10}).status_code == 422
        assert client.get('/api/nohm/me').status_code == 401
        assert client.get('/api/nohm/me/summary').status_code == 401
        assert client.post('/api/auth/nohm/logout', headers={'Authorization': 'Bearer test-token'}).status_code == 204
        auth_service.accounts.session_profile.return_value['role_code'] = 'STATE_ADMIN'
        assert client.get('/api/nohm/me', headers={'Authorization': 'Bearer test-token'}).status_code == 403


def test_nohm_account_management_has_no_geographic_mapping():
    from app.master_module.accounts import _check_scope
    database = Mock()
    database.scalar.return_value = 'NOHM_ADMIN'
    with pytest.MonkeyPatch.context() as monkeypatch:
        roles = table('role_master', column('role_code'), column('role_id'), column('is_active'))
        monkeypatch.setattr('app.master_module.accounts.reflect_table', lambda *args: roles)
        assert _check_scope(database, {'role_id': 6, 'email': 'nohm-officer'}) == 'NOHM_ADMIN'
        with pytest.raises(HTTPException) as error:
            _check_scope(database, {'role_id': 6, 'email': 'nohm-officer', 'state_lgd_code': 10})
        assert error.value.status_code == 422
