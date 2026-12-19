"""District sign-in rules with replaceable persistence, clock and token generation."""
import secrets
from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth import district_repository
from app.auth.admin_sessions import LOGIN_COOLDOWN, MAX_LOGIN_ATTEMPTS, SESSION_SECONDS, token_hash
from app.core.security import DUMMY_PIN_HASH, verify_pin
from app.database.session import get_db
from app.district_module.schemas import DistrictProfile


def unauthorized():
    return HTTPException(401, 'Sign in as District Nodal Officer to continue.', headers={'WWW-Authenticate': 'Bearer'})


def account_profile(row) -> DistrictProfile:
    if not row['is_active'] or not row['role_active'] or row['role_code'] != 'DISTRICT_ADMIN':
        raise HTTPException(403, 'An active District Administrator account is required.')
    if not row['district_lgd_code'] or not row['district_active'] or not row['state_active']:
        raise HTTPException(403, 'Your account must be assigned to an active district and state.')
    return DistrictProfile.model_validate(dict(row))


def verify_password(password, stored):
    try:
        return verify_pin(password, stored or DUMMY_PIN_HASH)
    except (ValueError, TypeError, OverflowError):
        return False


class DistrictAuthService:
    def __init__(self, db, *, accounts=district_repository, clock=None, token_factory=None):
        self.db = db
        self.accounts = accounts
        self.clock = clock or (lambda: datetime.now(timezone.utc))
        self.token_factory = token_factory or (lambda: secrets.token_urlsafe(32))

    def authenticate(self, token):
        if not token:
            raise unauthorized()
        row = self.accounts.session_profile(self.db, token_hash(token), self.clock())
        if row is None:
            raise unauthorized()
        return account_profile(row)

    def login(self, username, password):
        row = self.accounts.login_account(self.db, username)
        now = self.clock()
        retry_after = row['retry_after'] if row else None
        if retry_after and retry_after.tzinfo is None:
            retry_after = retry_after.replace(tzinfo=timezone.utc)
        if retry_after and retry_after > now:
            raise HTTPException(429, 'Too many sign-in attempts. Try again in a few minutes.')
        if not verify_password(password, row['password_hash'] if row else None) or row is None:
            if row and row['is_active'] and row['role_active'] and row['role_code'] == 'DISTRICT_ADMIN':
                attempts = 1 if retry_after else row['failed_attempts'] + 1
                self.accounts.record_failure(self.db, row['admin_id'], attempts,
                                             now + LOGIN_COOLDOWN if attempts >= MAX_LOGIN_ATTEMPTS else None)
                self.db.commit()
            raise HTTPException(401, 'The username or password is incorrect.', headers={'WWW-Authenticate': 'Bearer'})
        profile = account_profile(self.accounts.account_profile(self.db, row['admin_id']))
        token = self.token_factory()
        self.accounts.create_session(self.db, profile.admin_id, token_hash(token), now + timedelta(seconds=SESSION_SECONDS))
        self.db.commit()
        return {'access_token': token, 'expires_in': SESSION_SECONDS, 'district': profile}

    def logout(self, admin_id, token):
        self.accounts.revoke_session(self.db, admin_id, token_hash(token), self.clock())
        self.db.commit()


def get_district_auth_service(db: Session = Depends(get_db)) -> DistrictAuthService:
    return DistrictAuthService(db)
