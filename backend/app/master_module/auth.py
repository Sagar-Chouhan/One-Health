import re
import secrets
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import text
from sqlalchemy.exc import ProgrammingError
from sqlalchemy.orm import Session

from app.core.security import decode_access_token, hash_pin, verify_pin
from app.database.session import get_db
from app.auth.admin_sessions import (
    LOGIN_COOLDOWN, MAX_LOGIN_ATTEMPTS, SESSION_SECONDS, SUPER_ADMIN_CODE,
    normalize_email, token_hash,
)

admin_bearer = HTTPBearer(auto_error=False, scheme_name="MasterAdminBearer")
_dummy_hash = hash_pin(secrets.token_urlsafe(32))


@dataclass(frozen=True)
class Admin:
    admin_id: int
    account_name: str
    email: str
    role_id: int
    role_code: str
    role_name: str


def _query(db, statement, parameters):
    try:
        return db.execute(text(statement), parameters)
    except ProgrammingError as exc:
        if getattr(exc.orig, "sqlstate", None) == "42P01":
            raise HTTPException(503, "Master administration has not been set up.") from exc
        raise


def _permitted(row) -> bool:
    return row["role_code"] == SUPER_ADMIN_CODE and row["role_active"]


def _admin(row) -> Admin:
    return Admin(**{field: row[field] for field in Admin.__dataclass_fields__})


def _unauthenticated(detail: str = "Sign in as Super Admin to continue."):
    return HTTPException(401, detail, headers={"WWW-Authenticate": "Bearer"})


def _forbidden():
    return HTTPException(403, "Master data is restricted to Super Admins.")


def sign_in(db: Session, email: str, password: str) -> tuple[Admin, str]:
    row = _query(db, """
        SELECT a.*, r.role_code, r.role_name, r.is_active AS role_active
        FROM public.master_admin_account a
        JOIN public.role_master r USING (role_id)
        WHERE a.email = :email
        FOR UPDATE OF a
    """, {"email": normalize_email(email)}).mappings().one_or_none()

    now = datetime.now(timezone.utc)
    if row and row["retry_after"] and row["retry_after"] > now:
        raise HTTPException(429, "Too many sign-in attempts. Try again in a few minutes.")

    if not verify_pin(password, row["password_hash"] if row else _dummy_hash) or not row:
        if row and row["is_active"] and _permitted(row):
            attempts = 1 if row["retry_after"] else row["failed_attempts"] + 1
            _query(db, """
                UPDATE public.master_admin_account
                SET failed_attempts = :attempts, retry_after = :retry_after
                WHERE admin_id = :admin_id
            """, {"attempts": attempts, "retry_after": now + LOGIN_COOLDOWN if attempts >= MAX_LOGIN_ATTEMPTS else None,
                  "admin_id": row["admin_id"]})
            db.commit()
        raise _unauthenticated("The email or password is incorrect.")

    if not row["is_active"] or not _permitted(row):
        raise _forbidden()

    token = secrets.token_urlsafe(32)
    _query(db, """
        UPDATE public.master_admin_account SET failed_attempts = 0, retry_after = NULL
        WHERE admin_id = :admin_id
    """, {"admin_id": row["admin_id"]})
    _query(db, """
        INSERT INTO public.master_admin_session (token_hash, admin_id, expires_at)
        VALUES (:token_hash, :admin_id, :expires_at)
    """, {"token_hash": token_hash(token), "admin_id": row["admin_id"],
          "expires_at": now + timedelta(seconds=SESSION_SECONDS)})
    db.commit()
    return _admin(row), token


def current_admin(
    credentials: HTTPAuthorizationCredentials | None = Depends(admin_bearer),
    db: Session = Depends(get_db),
) -> Admin:
    if not credentials:
        raise _unauthenticated()

    token = credentials.credentials
    if not re.fullmatch(r"[\w-]{43}", token, re.ASCII):
        if decode_access_token(token):
            raise _forbidden()
        raise _unauthenticated()

    row = _query(db, """
        SELECT a.admin_id, a.account_name, a.email, a.role_id, a.is_active,
               r.role_code, r.role_name, r.is_active AS role_active
        FROM public.master_admin_session s
        JOIN public.master_admin_account a USING (admin_id)
        JOIN public.role_master r USING (role_id)
        WHERE s.token_hash = :token_hash AND s.revoked_at IS NULL
          AND s.expires_at > clock_timestamp()
        FOR SHARE OF a
    """, {"token_hash": token_hash(token)}).mappings().one_or_none()
    if not row:
        raise _unauthenticated()
    if not row["is_active"] or not _permitted(row):
        raise _forbidden()
    return _admin(row)


def sign_out(db: Session, credentials: HTTPAuthorizationCredentials, admin: Admin) -> None:
    _query(db, """
        UPDATE public.master_admin_session SET revoked_at = clock_timestamp()
        WHERE token_hash = :token_hash AND admin_id = :admin_id
    """, {"token_hash": token_hash(credentials.credentials), "admin_id": admin.admin_id})
    db.commit()
