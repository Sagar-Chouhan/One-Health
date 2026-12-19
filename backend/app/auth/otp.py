"""Email OTP + forgot-PIN flow for volunteers.

Three operations, all keyed by e-mail so they also work during registration
(before the volunteer row exists):

* ``send_otp``     — e-mail a fresh 6-digit OTP (valid OTP_EXPIRE_MINUTES).
* ``verify_otp``   — check a submitted OTP (or the configured MASTER_OTP).
* ``forgot_pin``   — reset the volunteer's login PIN and e-mail the new one.

OTPs are stored hashed in ``public.email_otp`` (never in plaintext). The PIN is
stored hashed in ``volunteer_registration.pin_hash``, so "forgot PIN" cannot
recover the old PIN — it sets a new one and e-mails that.
"""

from __future__ import annotations

import hmac
import logging
import secrets
import time

from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.common import mailer
from app.config.settings import settings
from app.core.security import hash_pin, verify_pin

logger = logging.getLogger(__name__)

PURPOSE_REGISTRATION = "REGISTRATION"
PURPOSE_FORGOT_PIN = "FORGOT_PIN"
PURPOSE_RESET_LINK = "RESET_LINK"
_VALID_PURPOSES = {PURPOSE_REGISTRATION, PURPOSE_FORGOT_PIN}

import re as _re

# Generic responses so the endpoints never reveal which e-mails are registered.
_SENT_MESSAGE = "If the e-mail is valid, an OTP has been sent to it."
_FORGOT_MESSAGE = "If an account exists for this e-mail, the login PIN has been sent to it."


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def _clean_email(email: str) -> str:
    return (email or "").strip().lower()


def _gen_digits(n: int) -> str:
    return "".join(secrets.choice("0123456789") for _ in range(n))


def _name_by_email(db: Session, email: str) -> str | None:
    return db.execute(
        text("SELECT volunteer_name FROM public.volunteer_registration WHERE lower(email) = :e ORDER BY volunteer_id LIMIT 1"),
        {"e": email},
    ).scalar_one_or_none()


# ---------------------------------------------------------------------------
# send OTP
# ---------------------------------------------------------------------------

def send_otp(db: Session, *, email: str, purpose: str = PURPOSE_REGISTRATION) -> dict:
    email = _clean_email(email)
    if not email or "@" not in email:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "A valid e-mail address is required.")
    if purpose not in _VALID_PURPOSES:
        purpose = PURPOSE_REGISTRATION

    if not mailer.is_configured():
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "E-mail is not configured on the server.")

    # Resend cooldown: refuse if an OTP for this e-mail+purpose was issued very recently.
    last = db.execute(
        text(
            """
            SELECT created_at FROM public.email_otp
            WHERE lower(email) = :e AND purpose = :p
            ORDER BY otp_id DESC LIMIT 1
            """
        ),
        {"e": email, "p": purpose},
    ).scalar_one_or_none()
    if last is not None:
        age = db.execute(text("SELECT EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - :t))"), {"t": last}).scalar_one()
        if age is not None and float(age) < settings.OTP_RESEND_COOLDOWN_SECONDS:
            wait = int(settings.OTP_RESEND_COOLDOWN_SECONDS - float(age))
            raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, f"Please wait {wait} seconds before requesting another OTP.")

    otp = _gen_digits(6)

    # Invalidate any earlier unconsumed OTPs for this e-mail+purpose, then store the new one hashed.
    db.execute(
        text(
            """
            UPDATE public.email_otp SET consumed_at = CURRENT_TIMESTAMP
            WHERE lower(email) = :e AND purpose = :p AND consumed_at IS NULL
            """
        ),
        {"e": email, "p": purpose},
    )
    db.execute(
        text(
            """
            INSERT INTO public.email_otp (email, purpose, otp_hash, expires_at)
            VALUES (:email, :purpose, :otp_hash,
                    CURRENT_TIMESTAMP + make_interval(mins => :mins))
            """
        ),
        {"email": email, "purpose": purpose, "otp_hash": hash_pin(otp), "mins": settings.OTP_EXPIRE_MINUTES},
    )
    db.commit()

    name = _name_by_email(db, email) or "Volunteer"
    validity = f"{settings.OTP_EXPIRE_MINUTES} minutes"
    text_body = (
        f"Dear {name},\n\n"
        f"Your One-Time Password (OTP) for proceeding with the Community One Health "
        f"Volunteer (COHV) registration process is {otp}. This OTP is valid for {validity}.\n\n"
        f"Please do not share this OTP with anyone.\n\n"
        f"Regards,\nSETU Team"
    )
    html_body = (
        '<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#1e293b">'
        f"<p>Dear <b>{name}</b>,</p>"
        f"<p>Your One-Time Password (OTP) for proceeding with the Community One Health "
        f"Volunteer (COHV) registration process is "
        f'<b style="font-size:20px;letter-spacing:3px;color:#157f3c">{otp}</b>. '
        f"This OTP is valid for <b>{validity}</b>.</p>"
        "<p>Please do not share this OTP with anyone.</p>"
        '<p style="margin-top:18px">Regards,<br><b style="color:#157f3c">SETU Team</b></p>'
        "</div>"
    )
    try:
        mailer.send_email(to=email, subject="SETU COHV Registration OTP", html_body=html_body, text_body=text_body)
    except mailer.MailNotConfigured:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "E-mail is not configured on the server.")
    except Exception as exc:  # noqa: BLE001
        logger.exception("Failed to send OTP e-mail")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, f"Could not send OTP e-mail: {exc}")

    logger.info("OTP sent to %s (purpose=%s)", email, purpose)
    return {"success": True, "message": _SENT_MESSAGE, "expires_in_minutes": settings.OTP_EXPIRE_MINUTES}


# ---------------------------------------------------------------------------
# verify OTP
# ---------------------------------------------------------------------------

def verify_otp(db: Session, *, email: str, otp: str, purpose: str = PURPOSE_REGISTRATION) -> dict:
    email = _clean_email(email)
    otp = (otp or "").strip()
    if not email or not otp:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "E-mail and OTP are required.")
    if purpose not in _VALID_PURPOSES:
        purpose = PURPOSE_REGISTRATION

    # Master OTP always verifies (break-glass / testing), same spirit as MASTER_KEY.
    if settings.MASTER_OTP and hmac.compare_digest(otp, settings.MASTER_OTP.strip()):
        logger.warning("AUDIT: MASTER_OTP used to verify %s (purpose=%s)", email, purpose)
        return {"success": True, "verified": True, "message": "OTP verified.", "master": True}

    row = db.execute(
        text(
            """
            SELECT otp_id, otp_hash, attempts, expires_at,
                   (expires_at < CURRENT_TIMESTAMP) AS expired
            FROM public.email_otp
            WHERE lower(email) = :e AND purpose = :p AND consumed_at IS NULL
            ORDER BY otp_id DESC LIMIT 1
            """
        ),
        {"e": email, "p": purpose},
    ).mappings().one_or_none()

    if row is None or row["expired"]:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "OTP is invalid or has expired. Please request a new one.")

    if row["attempts"] >= settings.OTP_MAX_ATTEMPTS:
        db.execute(text("UPDATE public.email_otp SET consumed_at = CURRENT_TIMESTAMP WHERE otp_id = :id"), {"id": row["otp_id"]})
        db.commit()
        raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, "Too many incorrect attempts. Please request a new OTP.")

    if not verify_pin(otp, row["otp_hash"]):
        db.execute(text("UPDATE public.email_otp SET attempts = attempts + 1 WHERE otp_id = :id"), {"id": row["otp_id"]})
        db.commit()
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Incorrect OTP.")

    db.execute(text("UPDATE public.email_otp SET consumed_at = CURRENT_TIMESTAMP WHERE otp_id = :id"), {"id": row["otp_id"]})
    db.commit()
    logger.info("OTP verified for %s (purpose=%s)", email, purpose)
    return {"success": True, "verified": True, "message": "OTP verified."}


# ---------------------------------------------------------------------------
# forgot PIN
# ---------------------------------------------------------------------------

def forgot_pin(db: Session, *, login: str) -> dict:
    """Reset the volunteer's PIN and e-mail the new one. ``login`` may be the
    e-mail, the Volunteer ID (volunteer_code) or the mobile number."""
    ident = (login or "").strip()
    if not ident:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "E-mail, Volunteer ID or mobile number is required.")
    if not mailer.is_configured():
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "E-mail is not configured on the server.")

    row = db.execute(
        text(
            """
            SELECT volunteer_id, volunteer_code, volunteer_name, email
            FROM public.volunteer_registration
            WHERE lower(email) = lower(:ident)
               OR volunteer_code = UPPER(:ident)
               OR mobile_no = :ident
            ORDER BY volunteer_id LIMIT 1
            """
        ),
        {"ident": ident},
    ).mappings().one_or_none()

    # Do not reveal whether the account exists.
    if row is None or not (row.get("email") or "").strip():
        logger.info("Forgot-PIN requested for unknown/empty-email identifier '%s'", ident)
        return {"success": True, "message": _FORGOT_MESSAGE}

    new_pin = _gen_digits(max(4, min(6, settings.PIN_RESET_LENGTH)))
    db.execute(
        text("UPDATE public.volunteer_registration SET pin_hash = :h, updated_at = CURRENT_TIMESTAMP WHERE volunteer_id = :id"),
        {"h": hash_pin(new_pin), "id": row["volunteer_id"]},
    )
    db.commit()

    name = row.get("volunteer_name") or "Volunteer"
    to_email = row["email"].strip()
    text_body = (
        f"Dear {name},\n\n"
        f"As requested, your SETU login PIN is {new_pin}.\n"
        f"Please keep your PIN confidential and do not share it with anyone.\n\n"
        f"Regards,\nSETU Team"
    )
    html_body = (
        '<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#1e293b">'
        f"<p>Dear <b>{name}</b>,</p>"
        f"<p>As requested, your SETU login PIN is "
        f'<b style="font-size:20px;letter-spacing:3px;color:#157f3c">{new_pin}</b>.</p>'
        "<p>Please keep your PIN confidential and do not share it with anyone.</p>"
        '<p style="margin-top:18px">Regards,<br><b style="color:#157f3c">SETU Team</b></p>'
        "</div>"
    )
    try:
        mailer.send_email(to=to_email, subject="Your SETU Login PIN", html_body=html_body, text_body=text_body)
    except Exception as exc:  # noqa: BLE001
        logger.exception("Failed to send forgot-PIN e-mail")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, f"Could not send PIN e-mail: {exc}")

    logger.info("PIN reset + e-mailed for volunteer %s", row["volunteer_code"])
    return {"success": True, "message": _FORGOT_MESSAGE}


# ---------------------------------------------------------------------------
# "Forgot password" via reset LINK (e-mail a link to the reset page)
# ---------------------------------------------------------------------------

_RESET_LINK_MESSAGE = "If an account exists for this e-mail, a reset link has been sent to it."


def _find_volunteer(db: Session, ident: str):
    return db.execute(
        text(
            """
            SELECT volunteer_id, volunteer_code, volunteer_name, email, pin_hash
            FROM public.volunteer_registration
            WHERE lower(email) = lower(:ident)
               OR volunteer_code = UPPER(:ident)
               OR mobile_no = :ident
            ORDER BY volunteer_id LIMIT 1
            """
        ),
        {"ident": ident},
    ).mappings().one_or_none()


def request_pin_reset(db: Session, *, login: str) -> dict:
    """E-mail a password-reset LINK (to the frontend reset page) to the
    volunteer. ``login`` may be e-mail, Volunteer ID or mobile number."""
    ident = (login or "").strip()
    if not ident:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "E-mail, Volunteer ID or mobile number is required.")
    if not mailer.is_configured():
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, "E-mail is not configured on the server.")

    row = _find_volunteer(db, ident)
    if row is None or not (row.get("email") or "").strip():
        logger.info("Reset-link requested for unknown/empty-email identifier '%s'", ident)
        return {"success": True, "message": _RESET_LINK_MESSAGE}

    email = row["email"].strip().lower()
    token = secrets.token_urlsafe(32)

    db.execute(
        text(
            """
            UPDATE public.email_otp SET consumed_at = CURRENT_TIMESTAMP
            WHERE lower(email) = :e AND purpose = :p AND consumed_at IS NULL
            """
        ),
        {"e": email, "p": PURPOSE_RESET_LINK},
    )
    db.execute(
        text(
            """
            INSERT INTO public.email_otp (email, purpose, otp_hash, expires_at)
            VALUES (:email, :purpose, :otp_hash,
                    CURRENT_TIMESTAMP + make_interval(mins => :mins))
            """
        ),
        {"email": email, "purpose": PURPOSE_RESET_LINK, "otp_hash": hash_pin(token),
         "mins": settings.RESET_LINK_EXPIRE_MINUTES},
    )
    db.commit()

    base = (settings.FRONTEND_BASE_URL or "").rstrip("/")
    from urllib.parse import quote
    link = f"{base}/reset-password?token={quote(token)}&email={quote(email)}"
    name = row.get("volunteer_name") or "Volunteer"
    mins = settings.RESET_LINK_EXPIRE_MINUTES

    text_body = (
        f"Dear {name},\n\n"
        f"We received a request to reset your SETU login PIN. "
        f"Click the link below to set a new PIN (valid for {mins} minutes):\n\n{link}\n\n"
        f"If you did not request this, please ignore this e-mail.\n\n"
        f"Regards,\nSETU Team"
    )
    html_body = (
        '<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#1e293b">'
        f"<p>Dear <b>{name}</b>,</p>"
        "<p>We received a request to reset your SETU login PIN. "
        f"Click the button below to set a new PIN (valid for <b>{mins} minutes</b>):</p>"
        f'<p style="margin:18px 0"><a href="{link}" '
        'style="background:#802b48;color:#fff;text-decoration:none;padding:10px 18px;'
        'border-radius:6px;font-weight:bold;display:inline-block">Reset my PIN</a></p>'
        f'<p style="font-size:12px;color:#64748b;word-break:break-all">Or paste this link: {link}</p>'
        "<p>If you did not request this, please ignore this e-mail.</p>"
        '<p style="margin-top:18px">Regards,<br><b style="color:#157f3c">SETU Team</b></p>'
        "</div>"
    )
    try:
        mailer.send_email(to=email, subject="Reset your SETU Login PIN", html_body=html_body, text_body=text_body)
    except Exception as exc:  # noqa: BLE001
        logger.exception("Failed to send reset-link e-mail")
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, f"Could not send reset e-mail: {exc}")

    logger.info("Reset link sent for volunteer %s", row["volunteer_code"])
    return {"success": True, "message": _RESET_LINK_MESSAGE}


def reset_pin(db: Session, *, email: str, token: str, new_pin: str) -> dict:
    """Finish a reset from the e-mailed link: verify the link token (which
    proves the volunteer owns the mailbox), then set the new PIN. The old PIN
    is NOT required — this is a 'forgot password' flow."""
    email = _clean_email(email)
    token = (token or "").strip()
    new_pin = (new_pin or "").strip()

    if not email or not token:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "The reset link is invalid or incomplete.")
    if not _re.fullmatch(r"[0-9]{4,6}", new_pin):
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "New PIN must be 4 to 6 digits.")

    # 1. Validate the link token (latest unconsumed, unexpired RESET_LINK for this e-mail).
    row = db.execute(
        text(
            """
            SELECT otp_id, otp_hash, attempts, (expires_at < CURRENT_TIMESTAMP) AS expired
            FROM public.email_otp
            WHERE lower(email) = :e AND purpose = :p AND consumed_at IS NULL
            ORDER BY otp_id DESC LIMIT 1
            """
        ),
        {"e": email, "p": PURPOSE_RESET_LINK},
    ).mappings().one_or_none()
    if row is None or row["expired"]:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "This reset link is invalid or has expired. Please request a new one.")
    if row["attempts"] >= settings.OTP_MAX_ATTEMPTS:
        db.execute(text("UPDATE public.email_otp SET consumed_at = CURRENT_TIMESTAMP WHERE otp_id = :id"), {"id": row["otp_id"]})
        db.commit()
        raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, "Too many attempts. Please request a new reset link.")
    if not verify_pin(token, row["otp_hash"]):
        db.execute(text("UPDATE public.email_otp SET attempts = attempts + 1 WHERE otp_id = :id"), {"id": row["otp_id"]})
        db.commit()
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "This reset link is invalid or has expired. Please request a new one.")

    # 2. Resolve the volunteer the link belongs to.
    vol = _find_volunteer(db, email)
    if vol is None:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "The reset link is invalid.")

    # 3. Set the new PIN and consume the link.
    db.execute(
        text("UPDATE public.volunteer_registration SET pin_hash = :h, updated_at = CURRENT_TIMESTAMP WHERE volunteer_id = :id"),
        {"h": hash_pin(new_pin), "id": vol["volunteer_id"]},
    )
    db.execute(text("UPDATE public.email_otp SET consumed_at = CURRENT_TIMESTAMP WHERE otp_id = :id"), {"id": row["otp_id"]})
    db.commit()
    logger.info("PIN reset via link for volunteer %s", vol["volunteer_code"])
    return {"success": True, "message": "Your PIN has been reset. Please sign in with your new PIN."}
