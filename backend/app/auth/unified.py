"""Unified email/password sign-in across administrator and supervisor accounts."""
import logging
import secrets
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.auth import district_repository, district_service, nohm_service, state_repository, state_service
from app.auth.admin_sessions import LOGIN_COOLDOWN, MAX_LOGIN_ATTEMPTS, SESSION_SECONDS, SUPER_ADMIN_CODE, token_hash
from app.auth.state import StateLoginRequest
from app.cohv_module.supervisors import repository as supervisors_repo
from app.core.security import DUMMY_PIN_HASH, create_access_token, verify_pin
from app.database.session import get_db

logger = logging.getLogger(__name__)
router = APIRouter(prefix='/api/auth', tags=['Authentication'])
INVALID_CREDENTIALS = 'Incorrect email or password.'


def _verify_password(password: str, stored: str | None) -> bool:
    try:
        return verify_pin(password, stored or DUMMY_PIN_HASH)
    except (ValueError, TypeError, OverflowError):
        return False


def _login_master_admin(db: Session, row, password: str) -> dict:
    now = datetime.now(timezone.utc)
    retry_after = row['retry_after']
    if retry_after and retry_after.tzinfo is None:
        retry_after = retry_after.replace(tzinfo=timezone.utc)
    if retry_after and retry_after > now:
        raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, 'Too many sign-in attempts. Try again in a few minutes.')

    if not _verify_password(password, row['password_hash']):
        if row['is_active'] and row['role_active']:
            attempts = 1 if retry_after else row['failed_attempts'] + 1
            state_repository.record_failure(
                db,
                row['admin_id'],
                attempts,
                now + LOGIN_COOLDOWN if attempts >= MAX_LOGIN_ATTEMPTS else None,
            )
            db.commit()
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS, headers={'WWW-Authenticate': 'Bearer'})

    if not row['is_active'] or not row['role_active']:
        raise HTTPException(status.HTTP_403_FORBIDDEN, 'This account is inactive.')

    role_code = row['role_code']
    admin_id = row['admin_id']
    if role_code == SUPER_ADMIN_CODE:
        role_key = 'super_admin'
        redirect = '/super-admin/masters'
        payload = {
            'account': {
                'admin_id': admin_id,
                'account_name': row['account_name'],
                'email': row['email'],
                'role_id': row['role_id'],
                'role_code': role_code,
            }
        }
    elif role_code == 'NOHM_ADMIN':
        profile = nohm_service.account_profile(state_repository.account_profile(db, admin_id))
        role_key = 'super'
        redirect = '/nohm-dashboard'
        payload = {'nohm': profile.model_dump()}
    elif role_code == 'STATE_ADMIN':
        profile = state_service.account_profile(state_repository.account_profile(db, admin_id))
        role_key = 'state'
        redirect = '/state-dashboard'
        payload = {'state': profile.model_dump()}
    elif role_code == 'DISTRICT_ADMIN':
        profile = district_service.account_profile(district_repository.account_profile(db, admin_id))
        role_key = 'district'
        redirect = '/district-dashboard'
        payload = {'district': profile.model_dump()}
    else:
        raise HTTPException(status.HTTP_403_FORBIDDEN, 'No dashboard is configured for this account role.')

    token = secrets.token_urlsafe(32)
    state_repository.create_session(db, admin_id, token_hash(token), now + timedelta(seconds=SESSION_SECONDS))
    db.commit()
    logger.info('Master admin %s (%s) signed in via unified login', admin_id, role_code)
    return {
        'role': role_key,
        'redirect': redirect,
        'access_token': token,
        'token_type': 'bearer',
        'expires_in': SESSION_SECONDS,
        **payload,
    }


def _login_supervisor(db: Session, email: str, password: str) -> dict:
    sup = supervisors_repo.find_by_email(db, email)
    if sup is None:
        _verify_password(password, DUMMY_PIN_HASH)
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS, headers={'WWW-Authenticate': 'Bearer'})

    if not sup['password_hash'] or not _verify_password(password, sup['password_hash']):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, INVALID_CREDENTIALS, headers={'WWW-Authenticate': 'Bearer'})

    if not sup['is_active']:
        raise HTTPException(status.HTTP_403_FORBIDDEN, 'This supervisor account is inactive.')

    token, expires_in = create_access_token(sup['supervisor_id'], sup['supervisor_code'], role='SUPERVISOR')
    logger.info('Supervisor %s signed in via unified login', sup['supervisor_code'])
    return {
        'role': 'supervisor',
        'redirect': '/supervisor-dashboard',
        'access_token': token,
        'token_type': 'bearer',
        'expires_in': expires_in,
        'supervisor': {
            'supervisor_id': sup['supervisor_id'],
            'supervisor_code': sup['supervisor_code'],
            'supervisor_name': sup['supervisor_name'],
            'designation': sup['designation'],
            'department_id': sup.get('department_id'),
            'department_name': sup['department_name'],
            'email': sup['email'],
            'state_lgd_code': sup['state_lgd_code'],
            'state_name': sup['state_name'],
            'district_lgd_code': sup['district_lgd_code'],
            'district_name': sup['district_name'],
            'block_lgd_code': sup['block_lgd_code'],
            'block_name': sup['block_name'],
        },
    }


@router.post('/unified-login')
def unified_login(data: StateLoginRequest, response: Response, db: Session = Depends(get_db)):
    """Authenticate an administrator or COHV supervisor using only email and password."""
    response.headers['Cache-Control'] = 'no-store'
    admin_row = state_repository.login_account(db, data.username)
    if admin_row is not None:
        return _login_master_admin(db, admin_row, data.password)
    return _login_supervisor(db, data.username, data.password)
