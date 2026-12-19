"""Account read projections for API clients; resolve labels in one batch."""
from sqlalchemy import bindparam, or_, select, text

from app.master_module.catalog import ADMIN_MASTER
from app.master_module.record_store import public_record, reflect_table


def label_search(db, account_table, query):
    roles = reflect_table(db.get_bind().engine, 'role_master')
    states = reflect_table(db.get_bind().engine, 'state_master')
    districts = reflect_table(db.get_bind().engine, 'district_master')
    return or_(
        account_table.c.role_id.in_(select(roles.c.role_id).where(roles.c.role_name.icontains(query, autoescape=True))),
        account_table.c.state_lgd_code.in_(select(states.c.state_lgd_code).where(states.c.state_name.icontains(query, autoescape=True))),
        account_table.c.district_lgd_code.in_(select(districts.c.district_lgd_code).where(districts.c.district_name.icontains(query, autoescape=True))),
    )


def present_accounts(db, records):
    rows = [public_record(ADMIN_MASTER, row) for row in records]
    if not rows:
        return rows
    statement = text('''
        SELECT a.admin_id, r.role_code, r.role_name, d.district_name,
               COALESCE(a.state_lgd_code, d.state_lgd_code) AS state_lgd_code,
               st.state_name
        FROM public.master_admin_account a
        LEFT JOIN public.role_master r ON r.role_id = a.role_id
        LEFT JOIN public.district_master d ON d.district_lgd_code = a.district_lgd_code
        LEFT JOIN public.state_master st ON st.state_lgd_code = COALESCE(a.state_lgd_code, d.state_lgd_code)
        WHERE a.admin_id IN :ids
    ''').bindparams(bindparam('ids', expanding=True))
    labels = {row['admin_id']: dict(row) for row in db.execute(statement, {'ids': [row['admin_id'] for row in rows]}).mappings()}
    for row in rows:
        names = labels.get(row['admin_id'], {})
        district = names.get('district_name')
        state = names.get('state_name')
        row.update(role_code=names.get('role_code'), role_name=names.get('role_name'), district_name=district, state_name=state)
        district_label = f'{district} ({state})' if district and state else district
        row['display_values'] = {
            'role_id': names.get('role_name'),
            'state_lgd_code': f'{state} ({names.get("state_lgd_code")})' if state else None,
            'district_lgd_code': f'{district_label} ({row["district_lgd_code"]})' if district_label else None,
        }
    return rows
