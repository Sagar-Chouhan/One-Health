"""Shared session policy for master-admin account authentication."""
import hashlib
import re
from datetime import timedelta

SESSION_SECONDS = 8 * 60 * 60
MAX_LOGIN_ATTEMPTS = 5
LOGIN_COOLDOWN = timedelta(minutes=10)
SUPER_ADMIN_CODE = "SUPER_ADMIN"


def normalize_email(value: str) -> str:
    value = value.strip().lower()
    if len(value) <= 254 and re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value):
        return value
    return ""


def token_hash(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()
