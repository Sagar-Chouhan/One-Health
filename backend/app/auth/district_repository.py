"""Database operations for district account authentication."""
from sqlalchemy import text
from sqlalchemy.exc import ProgrammingError
from fastapi import HTTPException

_ACCOUNT = '''
    SELECT a.admin_id, a.email, a.account_name, a.role_id, a.is_active,
           a.district_lgd_code, r.role_code, r.is_active AS role_active,
           d.district_name, d.is_active AS district_active,
           d.state_lgd_code, st.state_name, st.is_active AS state_active
    FROM public.master_admin_account a
    JOIN public.role_master r ON r.role_id = a.role_id
    LEFT JOIN public.district_master d ON d.district_lgd_code = a.district_lgd_code
    LEFT JOIN public.state_master st ON st.state_lgd_code = d.state_lgd_code
'''


def query(db, statement, parameters):
    try:
        return db.execute(text(statement), parameters)
    except ProgrammingError as exc:
        if getattr(exc.orig, 'sqlstate', None) in {'42P01', '42703'}:
            db.rollback()
            raise HTTPException(503, 'District login is not configured. Apply the master-admin district-scope migration.') from exc
        raise


def login_account(db, username):
    return query(db, '''
        SELECT a.*, r.role_code, r.is_active AS role_active
        FROM public.master_admin_account a JOIN public.role_master r ON r.role_id = a.role_id
        WHERE a.email = :username FOR UPDATE OF a
    ''', {'username': username}).mappings().one_or_none()


def account_profile(db, admin_id):
    return query(db, _ACCOUNT + ' WHERE a.admin_id = :admin_id', {'admin_id': admin_id}).mappings().one()


def session_profile(db, token_hash, now):
    return query(db, _ACCOUNT + '''
        JOIN public.master_admin_session session ON session.admin_id = a.admin_id
        WHERE session.token_hash = :token_hash AND session.revoked_at IS NULL AND session.expires_at > :now
    ''', {'token_hash': token_hash, 'now': now}).mappings().one_or_none()


def record_failure(db, admin_id, attempts, retry_after):
    query(db, '''
        UPDATE public.master_admin_account SET failed_attempts = :attempts, retry_after = :retry_after
        WHERE admin_id = :admin_id
    ''', {'attempts': attempts, 'retry_after': retry_after, 'admin_id': admin_id})


def create_session(db, admin_id, token_hash, expires_at):
    query(db, 'UPDATE public.master_admin_account SET failed_attempts = 0, retry_after = NULL WHERE admin_id = :admin_id', {'admin_id': admin_id})
    query(db, '''
        INSERT INTO public.master_admin_session (token_hash, admin_id, expires_at)
        VALUES (:token_hash, :admin_id, :expires_at)
    ''', {'token_hash': token_hash, 'admin_id': admin_id, 'expires_at': expires_at})


def revoke_session(db, admin_id, token_hash, now):
    query(db, '''
        UPDATE public.master_admin_session SET revoked_at = :now
        WHERE token_hash = :token_hash AND admin_id = :admin_id
    ''', {'token_hash': token_hash, 'admin_id': admin_id, 'now': now})
