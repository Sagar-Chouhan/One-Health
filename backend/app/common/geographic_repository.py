"""Oversight queries use account geography; only NOHM may query all states."""
from datetime import date

from sqlalchemy import bindparam, text
from sqlalchemy.orm import Session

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
    WHERE 1 = 1
'''
_SUPERVISORS = '''
    SELECT s.supervisor_id, s.supervisor_code, s.supervisor_name, s.designation,
           s.email, s.department_id, COALESCE(dm.department_name, s.department_name) AS department_name,
           s.state_lgd_code, st.state_name, s.district_lgd_code, d.district_name,
           s.block_lgd_code, b.block_name, s.is_active
    FROM public.cohv_supervisor s
    JOIN public.role_master r ON r.role_id = s.role_id AND r.role_code = 'SUPERVISOR' AND r.is_active
    LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
    LEFT JOIN public.block_master b ON b.block_lgd_code = s.block_lgd_code
    LEFT JOIN public.district_master d ON d.district_lgd_code = s.district_lgd_code
    LEFT JOIN public.state_master st ON st.state_lgd_code = s.state_lgd_code
    WHERE 1 = 1
'''


def _district_code(scope) -> int | None:
    return getattr(scope, 'district_lgd_code', None)


def _scope_sql(scope) -> str:
    return _SCOPE + _state_filter(scope, 'v') + (' AND v.district_lgd_code = :district' if _district_code(scope) is not None else '')


def _supervisors_sql(scope) -> str:
    return _SUPERVISORS + _state_filter(scope, 's') + (' AND s.district_lgd_code = :district' if _district_code(scope) is not None else '')


def _state_filter(scope, alias) -> str:
    if scope.state_lgd_code is not None:
        return f' AND {alias}.state_lgd_code = :state'
    if scope.role_code != 'NOHM_ADMIN':
        raise ValueError('Only NOHM accounts can query without a state scope.')
    return ''


def scope_params(scope) -> dict:
    _state_filter(scope, 'v')
    params = {'state': scope.state_lgd_code} if scope.state_lgd_code is not None else {}
    district = _district_code(scope)
    if district is not None:
        params['district'] = district
    return params


def _dates(column: str, from_date: date | None, to_date: date | None) -> str:
    return (f' AND {column} >= :from_date' if from_date else '') + (f' AND {column} <= :to_date' if to_date else '')


def activity_counts(db: Session, scope, *, group='district', from_date=None, to_date=None, ids=None) -> dict:
    """Batch all activity counts in one query, including supervisors with zero activity later."""
    group_column = {'district': '1', 'supervisor': 'v.supervisor_id', 'volunteer': 'v.volunteer_id'}[group]
    params = {**scope_params(scope), 'from_date': from_date, 'to_date': to_date}
    scoped = _scope_sql(scope)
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


def summary(db: Session, scope, *, from_date=None, to_date=None) -> dict:
    scope_sql = _scope_sql(scope)
    supervisors_sql = _supervisors_sql(scope)
    statuses = dict(db.execute(text('SELECT status, count(*) FROM (' + scope_sql + ') v GROUP BY status'), scope_params(scope)).all())
    supervisors = db.execute(text('SELECT count(*) AS total, SUM(CASE WHEN s.is_active THEN 1 ELSE 0 END) AS active FROM (' + supervisors_sql + ') s'), scope_params(scope)).mappings().one()
    unassigned = db.execute(text('''
        WITH scoped_volunteers AS (''' + scope_sql + '''), scoped_supervisors AS (''' + supervisors_sql + ''')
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


def supervisors(db: Session, scope, *, from_date=None, to_date=None) -> list[dict]:
    params = scope_params(scope)
    rows = db.execute(text(_supervisors_sql(scope) + ' ORDER BY s.supervisor_name, s.supervisor_id'), params).mappings().all()
    teams = {row['supervisor_id']: dict(row) for row in db.execute(text('''
        SELECT supervisor_id, count(*) AS team_total,
               SUM(CASE WHEN status = 'ACTIVE' THEN 1 ELSE 0 END) AS active_volunteers,
               SUM(CASE WHEN status = 'PENDING' THEN 1 ELSE 0 END) AS pending_approvals
        FROM (''' + _scope_sql(scope) + ''') v GROUP BY supervisor_id
    '''), params).mappings()}
    activities = activity_counts(db, scope, group='supervisor', from_date=from_date, to_date=to_date)
    return [{**dict(row), **teams.get(row['supervisor_id'], {}), **activities.get(row['supervisor_id'], {})} for row in rows]


def find_supervisor(db: Session, scope, supervisor_id: int) -> dict | None:
    row = db.execute(text(_supervisors_sql(scope) + ' AND s.supervisor_id = :supervisor_id'), {**scope_params(scope), 'supervisor_id': supervisor_id}).mappings().one_or_none()
    return dict(row) if row else None


def volunteers(db: Session, scope, *, page=1, page_size=25, supervisor_id=None, status=None, volunteer_id=None, from_date=None, to_date=None) -> dict:
    params = {**scope_params(scope), 'limit': page_size, 'offset': (page - 1) * page_size}
    scoped = _scope_sql(scope)
    for column, value in [('supervisor_id', supervisor_id), ('status', status), ('volunteer_id', volunteer_id)]:
        if value is not None:
            scoped += f' AND v.{column} = :{column}'
            params[column] = value
    total = db.execute(text('SELECT count(*) FROM (' + scoped + ') v'), params).scalar_one()
    rows = db.execute(text('''
        WITH scoped_volunteers AS (''' + scoped + '''), scoped_supervisors AS (''' + _supervisors_sql(scope) + ''')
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


def volunteer_ids(db: Session, scope) -> list[int]:
    return list(db.execute(text('SELECT volunteer_id FROM (' + _scope_sql(scope) + ') v'), scope_params(scope)).scalars())


def records(db: Session, scope, *, page=1, page_size=25, record_type=None, from_date=None, to_date=None) -> dict:
    definitions = {record_type: RECORDS[record_type]} if record_type else RECORDS
    queries = []
    for table, (date_column, pk, code, _metric) in definitions.items():
        queries.append(f'''
            SELECT '{table}' AS record_type, t.{pk} AS record_id, t.{code} AS record_code,
                   v.volunteer_id, v.volunteer_code, v.volunteer_name, v.state_lgd_code, st.state_name, v.district_lgd_code,
                   d.district_name,
                   t.{date_column} AS record_date, t.verification_status,
                   COALESCE((SELECT count(*)::int FROM public.record_verification_log l
                             WHERE l.entity_type = '{table.upper()}' AND l.entity_id = t.{pk}
                               AND l.escalation_type IS NOT NULL), 0) AS escalation_count,
                   EXISTS (SELECT 1 FROM public.record_verification_log l
                           WHERE l.entity_type = '{table.upper()}' AND l.entity_id = t.{pk}
                             AND l.escalation_type IN ('DISTRICT_NODAL', 'STATE_NODAL')) AS escalated_to_nodal,
                   (SELECT l.escalation_type FROM public.record_verification_log l
                    WHERE l.entity_type = '{table.upper()}' AND l.entity_id = t.{pk}
                      AND l.escalation_type IS NOT NULL
                    ORDER BY l.changed_at DESC, l.verification_log_id DESC LIMIT 1) AS latest_escalation_type
            FROM public.{table} t JOIN scoped_volunteers v ON v.volunteer_id = t.volunteer_id
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            WHERE 1 = 1 {_dates('t.' + date_column, from_date, to_date)}
        ''')
    cte = 'WITH scoped_volunteers AS (' + _scope_sql(scope) + '), records AS (' + ' UNION ALL '.join(queries) + ') '
    params = {**scope_params(scope), 'from_date': from_date, 'to_date': to_date, 'limit': page_size, 'offset': (page - 1) * page_size}
    total = db.execute(text(cte + 'SELECT count(*) FROM records'), params).scalar_one()
    rows = db.execute(text(cte + 'SELECT * FROM records ORDER BY escalated_to_nodal DESC, record_date DESC, record_type, record_id DESC LIMIT :limit OFFSET :offset'), params).mappings().all()
    return {'data': [dict(row) for row in rows], 'total': total, 'page': page, 'page_size': page_size}


def alerts(db: Session, scope, *, page=1, page_size=25, from_date=None, to_date=None) -> dict:
    base = '''
        FROM public.alert a JOIN (''' + _scope_sql(scope) + ''') v ON v.volunteer_id = a.volunteer_id
        LEFT JOIN public.alert_category_master ac ON ac.alert_category_id = a.alert_category_id
        LEFT JOIN public.department_master dm ON dm.department_id = a.department_id
        LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
        LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
        WHERE 1 = 1
    ''' + _dates('a.alert_date', from_date, to_date)
    params = {**scope_params(scope), 'from_date': from_date, 'to_date': to_date, 'limit': page_size, 'offset': (page - 1) * page_size}
    total = db.execute(text('SELECT count(*) ' + base), params).scalar_one()
    rows = db.execute(text('''
        SELECT a.alert_id, a.alert_code, a.volunteer_id, a.description, a.action_taken,
               a.closure_status, a.current_stage, a.alert_date, a.captured_at, a.created_at,
               COALESCE(NULLIF(a.event_category, ''), ac.alert_category_name) AS alert_name,
               a.risk_level AS severity, dm.department_name AS current_owner,
               v.volunteer_name, v.volunteer_code, v.state_lgd_code, st.state_name, v.district_lgd_code,
               d.district_name,
               COALESCE((SELECT count(*)::int FROM public.alert_escalation_log l WHERE l.alert_id = a.alert_id), 0) AS escalation_count,
               EXISTS (
                   SELECT 1 FROM public.alert_escalation_log l
                   WHERE l.alert_id = a.alert_id AND l.escalation_type IN ('DISTRICT_NODAL', 'STATE_NODAL')
               ) AS escalated_to_nodal,
               (SELECT l.escalation_type FROM public.alert_escalation_log l
                WHERE l.alert_id = a.alert_id ORDER BY l.action_at DESC, l.escalation_id DESC LIMIT 1) AS latest_escalation_type
    ''' + base + ' ORDER BY escalated_to_nodal DESC, a.alert_date DESC, a.alert_id DESC LIMIT :limit OFFSET :offset'), params).mappings().all()
    return {'data': [dict(row) for row in rows], 'total': total, 'page': page, 'page_size': page_size}


def stories(db: Session, scope, *, page=1, page_size=12) -> dict:
    level = 'state' if getattr(scope, 'district_lgd_code', None) is None else 'district'
    if getattr(scope, 'role_code', None) == 'NOHM_ADMIN' and scope.state_lgd_code is None:
        level = 'national'
    base = ''' FROM public.success_story s JOIN (''' + _scope_sql(scope) + ''') v ON v.volunteer_id = s.volunteer_id
        LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
        LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
    '''
    params = {**scope_params(scope), 'scope_level': level, 'limit': page_size, 'offset': (page - 1) * page_size}
    total = db.execute(text('SELECT count(*)' + base), params).scalar_one()
    rows = db.execute(text('''
        SELECT s.story_id, s.story_code, s.title, s.story_date, s.location_text,
               s.one_health_issue, s.situation, s.action_taken, s.outcome,
               v.volunteer_name, v.department_name, st.state_name, d.district_name,
               :scope_level AS level
    ''' + base + ' ORDER BY s.story_date DESC, s.story_id DESC LIMIT :limit OFFSET :offset'), params).mappings().all()
    return {'data': [dict(row) for row in rows], 'total': total, 'page': page, 'page_size': page_size}
