"""Minimal SMTP mailer for outbound report e-mails.

Uses the standard library only (smtplib + email). Configuration comes from
settings (SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, SMTP_TLS, MAIL_FROM).
"""

from __future__ import annotations

import smtplib
import ssl
from email.message import EmailMessage
from email.utils import formataddr
from typing import Iterable

from app.config.settings import settings


class MailNotConfigured(RuntimeError):
    """Raised when an e-mail send is attempted but SMTP is not configured."""


def is_configured() -> bool:
    return bool(settings.SMTP_HOST and settings.SMTP_USER)


def send_email(
    *,
    to: str,
    subject: str,
    html_body: str,
    text_body: str | None = None,
    attachments: Iterable[tuple[str, bytes, str]] = (),
) -> None:
    """Send one HTML e-mail with optional attachments.

    attachments: iterable of (filename, content_bytes, mime_subtype) where
    mime_subtype is e.g. "csv", "html", "pdf" under the right maintype.
    Raises MailNotConfigured if SMTP settings are missing, or the underlying
    smtplib error on failure.
    """
    if not is_configured():
        raise MailNotConfigured("SMTP is not configured on this server.")

    from_addr = settings.MAIL_FROM or settings.SMTP_USER
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = formataddr((settings.MAIL_FROM_NAME or "SETU", from_addr))
    msg["To"] = to
    msg.set_content(text_body or "Your report is attached. Please view in an HTML-capable client.")
    msg.add_alternative(html_body, subtype="html")

    for filename, content, subtype in attachments:
        maintype = "text" if subtype in ("csv", "html", "plain") else "application"
        if subtype == "pdf":
            maintype, subtype = "application", "pdf"
        msg.add_attachment(content, maintype=maintype, subtype=subtype, filename=filename)

    context = ssl.create_default_context()
    if settings.SMTP_TLS:
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=30) as server:
            server.ehlo()
            server.starttls(context=context)
            server.ehlo()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(msg)
    else:
        with smtplib.SMTP_SSL(settings.SMTP_HOST, settings.SMTP_PORT, context=context, timeout=30) as server:
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(msg)
