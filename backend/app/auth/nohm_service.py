"""NOHM accounts use the existing revocable administrator session policy."""
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth.state_service import StateAuthService
from app.database.session import get_db
from app.nohm_module.schemas import NohmProfile


def account_profile(row) -> NohmProfile:
    if not row['is_active'] or not row['role_active'] or row['role_code'] != 'NOHM_ADMIN':
        raise HTTPException(403, 'An active NOHM / NCDC Administrator account is required.')
    return NohmProfile(**{key: row[key] for key in ('admin_id', 'account_name', 'email', 'role_id')})


class NohmAuthService(StateAuthService):
    role_code = 'NOHM_ADMIN'
    profile_key = 'nohm'
    profile_builder = staticmethod(account_profile)
    sign_in_message = 'Sign in as NOHM / NCDC to continue.'


def get_nohm_auth_service(db: Session = Depends(get_db)) -> NohmAuthService:
    return NohmAuthService(db)
