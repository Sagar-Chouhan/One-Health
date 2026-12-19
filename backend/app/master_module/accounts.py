"""Super Admin account management, sharing the existing master CRUD contract."""
import re

from fastapi import HTTPException
from sqlalchemy import func, insert, select, text, update

from app.core.security import hash_pin
from app.auth.admin_sessions import normalize_email
from app.master_module.accounts_repository import present_accounts
from app.master_module.catalog import ADMIN_MASTER
from app.master_module.record_store import (
    audit_record, check_version, get_master_table, new_value,
    fetch_record, reflect_table, write_transaction,
)


def _values(db, data, *, creating):
    spec, table = get_master_table(db, ADMIN_MASTER)
    allowed = (*spec.editable, *spec.create_fields) if creating else spec.update_fields
    unexpected = sorted(data.keys() - set(allowed))
    if unexpected:
        raise HTTPException(422, f"These fields are read-only: {', '.join(unexpected)}.")
    values = {}
    for field, value in data.items():
        if field == "password":
            if value is None and not creating:
                continue
            if not isinstance(value, str) or not 1 <= len(value) <= 256 or "\x00" in value:
                raise HTTPException(422, "Password must be between 1 and 256 characters.")
            values["password_hash"] = hash_pin(value)
        else:
            values[field] = new_value(table.c[field], value)
    if "email" in values:
        values["email"] = values["email"].lower()
        if not re.fullmatch(r"[^\s]+", values["email"]):
            raise HTTPException(422, "Username cannot contain spaces.")
    if creating:
        missing = [key for key in ("account_name", "email", "role_id", "password_hash") if values.get(key) is None]
        if missing:
            raise HTTPException(422, "Required fields: " + ', '.join(key.replace('_hash', '') for key in missing))
    return values


def _check_scope(db, account, *, allow_super_admin=False):
    roles = reflect_table(db.get_bind().engine, "role_master")
    role = db.scalar(select(roles.c.role_code).where(
        roles.c.role_id == account["role_id"], roles.c.is_active,
    ).with_for_update(read=True))
    if role is None:
        raise HTTPException(422, "Select an active role.")
    if role == "SUPER_ADMIN" and not allow_super_admin:
        raise HTTPException(422, "Super Admin cannot be assigned from this account form.")
    if role in {"SUPER_ADMIN", "NOHM_ADMIN"}:
        if role == "SUPER_ADMIN" and not normalize_email(account["email"]):
            raise HTTPException(422, "Super Admin accounts require a valid email address as username.")
        if account.get("state_lgd_code") is not None or account.get("district_lgd_code") is not None:
            raise HTTPException(422, "Geographic mapping does not apply to national administrator accounts.")
        return role
    if role == "STATE_ADMIN":
        if account.get("district_lgd_code") is not None:
            raise HTTPException(422, "District mapping applies only to District Admin accounts.")
        if account.get("state_lgd_code") is None:
            raise HTTPException(422, "Select a state for this State Admin account.")
        active = db.scalar(text('''
            SELECT state_lgd_code FROM public.state_master
            WHERE state_lgd_code = :state AND is_active
            FOR SHARE
        '''), {'state': account['state_lgd_code']})
        if active is None:
            raise HTTPException(422, "Select an active state for this State Admin account.")
        return role
    if role != "DISTRICT_ADMIN":
        if account.get("state_lgd_code") is not None or account.get("district_lgd_code") is not None:
            raise HTTPException(422, "State and district mappings apply only to State and District Admin accounts.")
        return role
    if account.get("state_lgd_code") is not None:
        raise HTTPException(422, "State mapping applies only to State Admin accounts.")
    if account.get("district_lgd_code") is None:
        raise HTTPException(422, "Select a district for this District Admin account.")
    active = db.scalar(text('''
        SELECT d.district_lgd_code FROM public.district_master d
        JOIN public.state_master s ON s.state_lgd_code = d.state_lgd_code
        WHERE d.district_lgd_code = :district AND d.is_active AND s.is_active
        FOR SHARE OF d, s
    '''), {'district': account['district_lgd_code']})
    if active is None:
        raise HTTPException(422, "Select an active district in an active state.")
    return role


def create_account(db, data, admin_id):
    spec, table = get_master_table(db, ADMIN_MASTER)
    values = _values(db, data, creating=True)
    _check_scope(db, values)
    with write_transaction(db):
        created = dict(db.execute(insert(table).values(**values).returning(table)).mappings().one())
        audit_record(db, ADMIN_MASTER, created[spec.key], "CREATE", {}, created, admin_id, created['updated_at'])
    return present_accounts(db, [created])[0]


def update_account(db, record_key, expected_updated_at, data, admin_id):
    spec, table = get_master_table(db, ADMIN_MASTER)
    where, row = fetch_record(db, table, spec, record_key, lock=True)
    check_version(row, expected_updated_at)
    values = _values(db, data, creating=False)
    merged = dict(row) | values
    role = _check_scope(db, merged, allow_super_admin=row['role_id'] == merged['role_id'])
    if row[spec.key] == admin_id and (not merged['is_active'] or role != 'SUPER_ADMIN'):
        raise HTTPException(409, "You cannot deactivate or remove the Super Admin role from your own signed-in account.")
    changes = {key: value for key, value in values.items() if row[key] != value}
    if not changes:
        return present_accounts(db, [row])[0]
    if 'password_hash' in changes:
        changes.update(failed_attempts=0, retry_after=None)
    with write_transaction(db):
        updated = dict(db.execute(update(table).where(where).values(
            **changes, updated_at=func.greatest(func.clock_timestamp(), table.c.updated_at + text("INTERVAL '1 microsecond'")),
        ).returning(table)).mappings().one())
        if set(changes) & {'password_hash', 'email', 'role_id', 'state_lgd_code', 'district_lgd_code', 'is_active'}:
            db.execute(text('''
                UPDATE public.master_admin_session SET revoked_at = clock_timestamp()
                WHERE admin_id = :admin_id AND revoked_at IS NULL
            '''), {'admin_id': row[spec.key]})
        audit_record(db, ADMIN_MASTER, row[spec.key], "UPDATE", {key: row[key] for key in changes},
               changes, admin_id, updated['updated_at'])
    return present_accounts(db, [updated])[0]
