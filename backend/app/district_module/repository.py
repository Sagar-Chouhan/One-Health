"""District queries always derive geography from the authenticated account."""
from datetime import date

from sqlalchemy import bindparam, text
from sqlalchemy.orm import Session

from app.district_module.schemas import DistrictProfile

# The registry is application-owned; request values never become SQL identifiers.
RECORDS = {
    'event_report': ('event_date', 'event_report_id', 'event_report_code', 'events'),
    'referral': ('referral_date', 'referral_id', 'referral_code', 'referrals'),
    'sample_support': ('sample_date', 'sample_id', 'sample_code', 'samples'),
    'awareness_activity': ('activity_date', 'awareness_id', 'awareness_code', 'awareness'),
    'training_imparted': ('training_date', 'training_imparted_id', 'training_imparted_code', 'imparted'),
    'training_attended': ('training_date', 'training_attended_id', 'training_attended_code', 'attended'),
    'meeting_attended': ('meeting_date', 'meeting_id', 'meeting_code', 'meetings'),
    'success_story': ('story_date', 'story_id', 'story_code', 'stories'),
    'area_coverage': ('period_from', 'coverage_id', 'coverage_code', 'coverage'),
}
METRICS = ('events', 'referrals', 'samples', 'awareness', 'imparted', 'attended')
_SCOPE = '''
    SELECT v.* FROM public.volunteer_registration v
    WHERE v.state_lgd_code = :state AND v.district_lgd_code = :district
'''
_SUPERVISORS = '''
    SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name, s.designation,
           s.email, s.department_id, COALESCE(dm.department_name, s.department_name) AS department_name,
           s.state_lgd_code, s.district_lgd_code, s.block_lgd_code, b.block_name, s.is_active
    FROM public.cohv_supervisor s
    JOIN public.role_master r ON r.role_id = s.role_id AND r.role_code = 'SUPERVISOR' AND r.is_active
    LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
    LEFT JOIN public.block_master b ON b.block_lgd_code = s.block_lgd_code
    WHERE s.state_lgd_code = :state AND s.district_lgd_code = :district
'''


def scope_params(scope: DistrictProfile) -> dict:
    return {'state': scope.state_lgd_code, 'district': scope.district_lgd_code}


def _dates(column: str, from_date: date | None, to_date: date | None) -> str:
    return (f' AND {column} >= :from_date' if from_date else '') + (f' AND {column} <= :to_date' if to_date else '')


def activity_counts(db: Session, scope: DistrictProfile, *, group='district', from_date=None, to_date=None, ids=None) -> dict:
    """Batch all activity counts in one query, including supervisors with zero activity later."""
    group_column = {'district': '1', 'supervisor': 'v.supervisor_id', 'volunteer': 'v.volunteer_id'}[group]
    params = {**scope_params(scope), 'from_date': from_date, 'to_date': to_date}
    scoped = _SCOPE
    if ids is not None:
        if not ids:
            return {}
        scoped += ' AND v.volunteer_id IN :ids'
        params['ids'] = ids
    queries = []
    for table, (date_column, _pk, _code, metric) in RECORDS.items():
        queries.append(f'''
            SELECT {group_column} AS owner_id, '{metric}' AS metric, count(*) AS total,
                   SUM(CASE WHEN t.verification_status IN ('SUBMITTED', 'UNDER_REVIEW') THEN 1 ELSE 0 END) AS pending,
                   SUM(CASE WHEN t.verification_status = 'VERIFIED' THEN 1 ELSE 0 END) AS verified,
                   {'SUM(CASE WHEN NOT t.is_followed_up THEN 1 ELSE 0 END)' if table == 'referral' else '0'} AS followups,
                   0 AS open_alerts
            FROM public.{table} t JOIN scoped_volunteers v ON v.volunteer_id = t.volunteer_id
            WHERE 1 = 1 {_dates('t.' + date_column, from_date, to_date)}
            {f'GROUP BY {group_column}' if group != 'district' else ''}
        ''')
    queries.append(f'''
        SELECT {group_column} AS owner_id, 'alerts' AS metric, count(*) AS total,
               0 AS pending, 0 AS verified, 0 AS followups,
               SUM(CASE WHEN t.closure_status = 'OPEN' THEN 1 ELSE 0 END) AS open_alerts
        FROM public.alert t JOIN scoped_volunteers v ON v.volunteer_id = t.volunteer_id
        WHERE 1 = 1 {_dates('t.alert_date', from_date, to_date)}
        {f'GROUP BY {group_column}' if group != 'district' else ''}
    ''')
    statement = text('WITH scoped_volunteers AS (' + scoped + ') ' + ' UNION ALL '.join(queries))
    if ids is not None:
        statement = statement.bindparams(bindparam('ids', expanding=True))
    result = {}
    for row in db.execute(statement, params).mappings():
        owner = result.setdefault(row['owner_id'], {'activity': dict.fromkeys(METRICS, 0), 'awaiting_verification': 0,
            'verified_records': 0, 'total_records': 0, 'followups': 0, 'open_alerts': 0})
        total = row['total'] or 0
        metric = row['metric']
        owner[metric] = total
        if metric in METRICS:
            owner['activity'][metric] = total
        if metric != 'alerts':
            owner['total_records'] += total
        owner['awaiting_verification'] += row['pending'] or 0
        owner['verified_records'] += row['verified'] or 0
        owner['followups'] += row['followups'] or 0
        owner['open_alerts'] += row['open_alerts'] or 0
    return result


def summary(db: Session, scope: DistrictProfile, *, from_date=None, to_date=None) -> dict:
    statuses = dict(db.execute(text('SELECT status, count(*) FROM (' + _SCOPE + ') v GROUP BY status'), scope_params(scope)).all())
    supervisors = db.execute(text('SELECT count(*) AS total, SUM(CASE WHEN s.is_active THEN 1 ELSE 0 END) AS active FROM (' + _SUPERVISORS + ') s'), scope_params(scope)).mappings().one()
    unassigned = db.execute(text('''
        WITH scoped_volunteers AS (''' + _SCOPE + '''), scoped_supervisors AS (''' + _SUPERVISORS + ''')
        SELECT count(*) FROM scoped_volunteers v
        LEFT JOIN scoped_supervisors s ON s.supervisor_id = v.supervisor_id
        WHERE s.supervisor_id IS NULL
    '''), scope_params(scope)).scalar_one()
    counts = activity_counts(db, scope, from_date=from_date, to_date=to_date).get(1, {})
    return {
        'team_total': sum(statuses.values()), 'pending_approvals': statuses.get('PENDING', 0),
        'active_count': statuses.get('ACTIVE', 0), 'suspended_count': statuses.get('SUSPENDED', 0),
        'inactive_count': statuses.get('INACTIVE', 0), 'rejected_count': statuses.get('REJECTED', 0),
        'supervisor_total': supervisors['total'], 'active_supervisors': supervisors['active'] or 0,
        'inactive_supervisors': supervisors['total'] - (supervisors['active'] or 0),
        'unassigned_volunteers': unassigned,
        'awaiting_verification': counts.get('awaiting_verification', 0), 'total_visits': counts.get('events', 0),
        'alerts_generated': counts.get('alerts', 0), 'open_alerts': counts.get('open_alerts', 0),
        'referrals': counts.get('referrals', 0), 'referrals_followup': counts.get('followups', 0),
        'samples': counts.get('samples', 0), 'awareness': counts.get('awareness', 0),
        'trainings_imparted': counts.get('imparted', 0), 'trainings_attended': counts.get('attended', 0),
        'meetings': counts.get('meetings', 0), 'success_stories': counts.get('stories', 0),
    }


def supervisors(db: Session, scope: DistrictProfile, *, from_date=None, to_date=None) -> list[dict]:
    params = scope_params(scope)
    rows = db.execute(text(_SUPERVISORS + ' ORDER BY s.supervisor_name, s.supervisor_id'), params).mappings().all()
    teams = {row['supervisor_id']: dict(row) for row in db.execute(text('''
        SELECT supervisor_id, count(*) AS team_total,
               SUM(CASE WHEN status = 'ACTIVE' THEN 1 ELSE 0 END) AS active_volunteers,
               SUM(CASE WHEN status = 'PENDING' THEN 1 ELSE 0 END) AS pending_approvals
        FROM (''' + _SCOPE + ''') v GROUP BY supervisor_id
    '''), params).mappings()}
    activities = activity_counts(db, scope, group='supervisor', from_date=from_date, to_date=to_date)
    return [{**dict(row), **teams.get(row['supervisor_id'], {}), **activities.get(row['supervisor_id'], {})} for row in rows]


def find_supervisor(db: Session, scope: DistrictProfile, supervisor_id: int) -> dict | None:
    row = db.execute(text(_SUPERVISORS + ' AND s.supervisor_id = :supervisor_id'), {**scope_params(scope), 'supervisor_id': supervisor_id}).mappings().one_or_none()
    return dict(row) if row else None


def volunteers(db: Session, scope: DistrictProfile, *, page=1, page_size=25, supervisor_id=None, status=None, volunteer_id=None, from_date=None, to_date=None) -> dict:
    params = {**scope_params(scope), 'limit': page_size, 'offset': (page - 1) * page_size}
    scoped = _SCOPE
    for column, value in [('supervisor_id', supervisor_id), ('status', status), ('volunteer_id', volunteer_id)]:
        if value is not None:
            scoped += f' AND v.{column} = :{column}'
            params[column] = value
    total = db.execute(text('SELECT count(*) FROM (' + scoped + ') v'), params).scalar_one()
    rows = db.execute(text('''
        WITH scoped_volunteers AS (''' + scoped + '''), scoped_supervisors AS (''' + _SUPERVISORS + ''')
        SELECT v.volunteer_id, v.volunteer_code, v.volunteer_name, v.status, v.department_id,
               COALESCE(dm.department_name, v.department_name) AS department_name, pr.profession_name AS designation,
               v.state_lgd_code, st.state_name, v.district_lgd_code, d.district_name, v.block_lgd_code, b.block_name,
               v.village_lgd_code, vm.village_name, v.reg_latitude, v.reg_longitude,
               s.supervisor_id, s.supervisor_code, s.supervisor_name
        FROM scoped_volunteers v
        LEFT JOIN scoped_supervisors s ON s.supervisor_id = v.supervisor_id
        LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
        LEFT JOIN public.profession_master pr ON pr.profession_id = v.profession_id
        LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
        LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code AND d.state_lgd_code = v.state_lgd_code
        LEFT JOIN public.block_master b ON b.block_lgd_code = v.block_lgd_code
        LEFT JOIN public.village_master vm ON vm.village_lgd_code = v.village_lgd_code
        ORDER BY v.volunteer_name, v.volunteer_id LIMIT :limit OFFSET :offset
    '''), params).mappings().all()
    activities = activity_counts(db, scope, group='volunteer', from_date=from_date, to_date=to_date, ids=[row['volunteer_id'] for row in rows])
    return {'data': [{**dict(row), 'activity': activities.get(row['volunteer_id'], {}).get('activity', dict.fromkeys(METRICS, 0))} for row in rows],
            'total': total, 'page': page, 'page_size': page_size}


def volunteer_ids(db: Session, scope: DistrictProfile) -> list[int]:
    return list(db.execute(text('SELECT volunteer_id FROM (' + _SCOPE + ') v'), scope_params(scope)).scalars())


def records(db: Session, scope: DistrictProfile, *, page=1, page_size=25, record_type=None, from_date=None, to_date=None) -> dict:
    definitions = {record_type: RECORDS[record_type]} if record_type else RECORDS
    queries = []
    for table, (date_column, pk, code, _metric) in definitions.items():
        queries.append(f'''
            SELECT '{table}' AS record_type, t.{pk} AS record_id, t.{code} AS record_code,
                   v.volunteer_id, v.volunteer_code, v.volunteer_name,
                   t.{date_column} AS record_date, t.verification_status
            FROM public.{table} t JOIN scoped_volunteers v ON v.volunteer_id = t.volunteer_id
            WHERE 1 = 1 {_dates('t.' + date_column, from_date, to_date)}
        ''')
    cte = 'WITH scoped_volunteers AS (' + _SCOPE + '), records AS (' + ' UNION ALL '.join(queries) + ') '
    params = {**scope_params(scope), 'from_date': from_date, 'to_date': to_date, 'limit': page_size, 'offset': (page - 1) * page_size}
    total = db.execute(text(cte + 'SELECT count(*) FROM records'), params).scalar_one()
    rows = db.execute(text(cte + 'SELECT * FROM records ORDER BY record_date DESC, record_type, record_id DESC LIMIT :limit OFFSET :offset'), params).mappings().all()
    return {'data': [dict(row) for row in rows], 'total': total, 'page': page, 'page_size': page_size}


def alerts(db: Session, scope: DistrictProfile, *, page=1, page_size=25, from_date=None, to_date=None) -> dict:
    base = '''
        FROM public.alert a JOIN (''' + _SCOPE + ''') v ON v.volunteer_id = a.volunteer_id
        LEFT JOIN public.alert_category_master ac ON ac.alert_category_id = a.alert_category_id
        LEFT JOIN public.department_master dm ON dm.department_id = a.department_id
        WHERE 1 = 1
    ''' + _dates('a.alert_date', from_date, to_date)
    params = {**scope_params(scope), 'from_date': from_date, 'to_date': to_date, 'limit': page_size, 'offset': (page - 1) * page_size}
    total = db.execute(text('SELECT count(*) ' + base), params).scalar_one()
    rows = db.execute(text('''
        SELECT a.alert_id, a.alert_code, a.volunteer_id, a.description, a.action_taken,
               a.closure_status, a.current_stage, a.alert_date, a.created_at,
               COALESCE(NULLIF(a.event_category, ''), ac.alert_category_name) AS alert_name,
               a.risk_level AS severity, dm.department_name AS current_owner,
               v.volunteer_name, v.volunteer_code
    ''' + base + ' ORDER BY a.alert_date DESC, a.alert_id DESC LIMIT :limit OFFSET :offset'), params).mappings().all()
    return {'data': [dict(row) for row in rows], 'total': total, 'page': page, 'page_size': page_size}


def stories(db: Session, scope: DistrictProfile, *, page=1, page_size=12) -> dict:
    base = ' FROM public.success_story s JOIN (' + _SCOPE + ') v ON v.volunteer_id = s.volunteer_id '
    params = {**scope_params(scope), 'limit': page_size, 'offset': (page - 1) * page_size}
    total = db.execute(text('SELECT count(*)' + base), params).scalar_one()
    rows = db.execute(text('''
        SELECT s.story_id, s.story_code, s.title, s.story_date, s.location_text,
               s.one_health_issue, s.situation, s.action_taken, s.outcome,
               v.volunteer_name, v.department_name, 'district' AS level
    ''' + base + ' ORDER BY s.story_date DESC, s.story_id DESC LIMIT :limit OFFSET :offset'), params).mappings().all()
    return {'data': [dict(row) for row in rows], 'total': total, 'page': page, 'page_size': page_size}
