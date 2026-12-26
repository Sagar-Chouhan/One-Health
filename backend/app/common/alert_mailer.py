"""Email notification helpers for new alerts and alert escalations.

Uses the existing stdlib SMTP mailer (``app.common.mailer``) and settings from
``backend/.env``. All DB lookups happen synchronously inside the request so
background tasks only receive plain dicts and never hold open DB sessions.
"""

from __future__ import annotations

import html
import logging
from datetime import datetime, timedelta, timezone
from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.common import mailer
from app.config.settings import settings

logger = logging.getLogger(__name__)

_IST = timezone(timedelta(hours=5, minutes=30))
_BRAND = "#802b48"

_ESCALATION_LABELS = {
    "INTER_DEPARTMENT": "Inter-Department",
    "DISTRICT_NODAL": "District Nodal",
    "STATE_NODAL": "State Nodal",
}


def _format_ist(dt: datetime | None) -> str:
    if dt is None:
        return "—"
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    local_dt = dt.astimezone(_IST)
    return local_dt.strftime("%d-%m-%Y, %H:%M IST")


def _portal_url(path: str) -> str:
    base = (settings.FRONTEND_BASE_URL or "").rstrip("/")
    return f"{base}{path}" if base else path


def _join_location(ctx: dict[str, Any]) -> str:
    parts = [
        ctx.get("village_name"),
        ctx.get("block_name"),
        ctx.get("district_name"),
        ctx.get("state_name"),
    ]
    return ", ".join(p for p in parts if p) or "—"


def _load_alert_context(
    db: Session,
    *,
    alert_code: str | None = None,
    alert_id: int | None = None,
) -> dict[str, Any] | None:
    if alert_id is not None:
        where_sql, params = "a.alert_id = :val", {"val": alert_id}
    elif alert_code is not None:
        where_sql, params = "a.alert_code = :val", {"val": alert_code}
    else:
        return None

    row = db.execute(
        text(
            f"""
            SELECT a.alert_id,
                   a.alert_code,
                   COALESCE(NULLIF(a.event_category, ''), ac.alert_category_name, 'Health Alert') AS alert_name,
                   COALESCE(a.risk_level, 'MODERATE') AS severity,
                   a.description,
                   a.action_taken,
                   a.captured_at,
                   a.created_at,
                   v.volunteer_id,
                   v.volunteer_name,
                   v.volunteer_code,
                   v.supervisor_id AS assigned_supervisor_id,
                   sup.supervisor_name AS assigned_supervisor_name,
                   sup.email AS assigned_supervisor_email,
                   sup.is_active AS assigned_supervisor_active,
                   h.village_name,
                   h.block_name,
                   COALESCE(h.district_name, d.district_name) AS district_name,
                   COALESCE(h.state_name, st.state_name) AS state_name
            FROM public.alert a
            JOIN public.volunteer_registration v ON v.volunteer_id = a.volunteer_id
            LEFT JOIN public.alert_category_master ac ON ac.alert_category_id = a.alert_category_id
            LEFT JOIN public.cohv_supervisor sup ON sup.supervisor_id = v.supervisor_id
            LEFT JOIN public.v_village_hierarchy h ON h.village_lgd_code = a.village_lgd_code
            LEFT JOIN public.district_master d ON d.district_lgd_code = v.district_lgd_code
            LEFT JOIN public.state_master st ON st.state_lgd_code = v.state_lgd_code
            WHERE {where_sql}
            LIMIT 1
            """
        ),
        params,
    ).mappings().one_or_none()
    return dict(row) if row else None


def _render_alert_email(
    *,
    heading: str,
    intro: str,
    recipient_name: str,
    rows: list[tuple[str, str]],
    cta_label: str,
    cta_url: str,
) -> tuple[str, str]:
    esc = html.escape
    detail_rows_html = "".join(
        f"""
        <tr>
          <td style="padding:8px 12px;border-bottom:1px solid #e2e8f0;color:#64748b;font-size:12px;font-weight:700;text-transform:uppercase;width:160px;vertical-align:top;">{esc(label)}</td>
          <td style="padding:8px 12px;border-bottom:1px solid #e2e8f0;color:#0f172a;font-size:13px;vertical-align:top;">{esc(val)}</td>
        </tr>
        """
        for label, val in rows
    )
    html_body = f"""<!doctype html>
<html>
  <body style="margin:0;padding:0;background:#f8fafc;font-family:Arial,Helvetica,sans-serif;color:#0f172a;">
    <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#f8fafc;padding:24px 12px;">
      <tr>
        <td align="center">
          <table role="presentation" width="600" cellspacing="0" cellpadding="0" style="max-width:600px;width:100%;background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;">
            <tr>
              <td style="background:{_BRAND};padding:18px 24px;color:#ffffff;">
                <div style="font-size:11px;letter-spacing:0.08em;text-transform:uppercase;opacity:0.85;">SETU One Health</div>
                <div style="font-size:19px;font-weight:700;margin-top:4px;">{esc(heading)}</div>
              </td>
            </tr>
            <tr>
              <td style="padding:20px 24px;">
                <p style="margin:0 0 12px;font-size:14px;">Dear {esc(recipient_name or 'Sir / Madam')},</p>
                <p style="margin:0 0 16px;font-size:14px;color:#334155;line-height:1.5;">{esc(intro)}</p>
                <table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border:1px solid #e2e8f0;border-radius:8px;border-collapse:collapse;">
                  {detail_rows_html}
                </table>
                <div style="margin-top:20px;">
                  <a href="{esc(cta_url)}" style="display:inline-block;background:{_BRAND};color:#ffffff;text-decoration:none;font-size:13px;font-weight:700;padding:10px 18px;border-radius:8px;">
                    {esc(cta_label)}
                  </a>
                </div>
                <p style="margin:18px 0 0;font-size:12px;color:#64748b;line-height:1.4;">
                  This is an automated alert notification from SETU One Health. Please review and take necessary action on the portal.
                </p>
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
  </body>
</html>"""

    lines = [
        f"SETU One Health - {heading}",
        "",
        f"Dear {recipient_name or 'Sir / Madam'},",
        intro,
        "",
        *[f"{label}: {val}" for label, val in rows],
        "",
        f"{cta_label}: {cta_url}",
        "",
        "This is an automated alert notification from SETU One Health.",
    ]
    return html_body, "\n".join(lines)


def prepare_new_alert_email(db: Session, *, alert_code: str) -> list[dict[str, str]]:
    """Build email payload for the volunteer's assigned supervisor on a new alert."""
    ctx = _load_alert_context(db, alert_code=alert_code)
    if not ctx:
        return []

    to_email = (ctx.get("assigned_supervisor_email") or "").strip()
    if not to_email or not ctx.get("assigned_supervisor_active", True):
        logger.info("No active assigned supervisor email for alert %s; skipping.", alert_code)
        return []

    raised_at = _format_ist(ctx.get("captured_at") or ctx.get("created_at"))
    volunteer_label = " · ".join(p for p in (ctx.get("volunteer_name"), ctx.get("volunteer_code")) if p) or "—"
    rows = [
        ("Alert Code", ctx["alert_code"]),
        ("Alert Type", ctx["alert_name"]),
        ("Severity", ctx["severity"]),
        ("Raised At", raised_at),
        ("Volunteer", volunteer_label),
        ("Location", _join_location(ctx)),
        ("Description", ctx.get("description") or "—"),
        ("Action Taken", ctx.get("action_taken") or "—"),
    ]
    subject = f"[SETU Alert] {ctx['alert_code']} – {ctx['alert_name']} ({ctx['severity']})"
    html_body, text_body = _render_alert_email(
        heading="New Alert Raised",
        intro="A volunteer assigned to you has raised a new health alert that requires your review.",
        recipient_name=ctx.get("assigned_supervisor_name") or "Supervisor",
        rows=rows,
        cta_label="Open Alert Queue",
        cta_url=_portal_url("/supervisor-approvals?seg=alerts"),
    )
    return [{"to": to_email, "subject": subject, "html_body": html_body, "text_body": text_body, "tag": alert_code}]


def prepare_escalation_emails(
    db: Session,
    *,
    alert_id: int,
    from_supervisor_id: int,
    escalation_type: str,
    target_supervisor_ids: list[int] | None = None,
    target_admin_ids: list[int] | None = None,
    remarks: str | None = None,
) -> list[dict[str, str]]:
    """Build email payloads for recipients of a supervisor alert escalation."""
    ctx = _load_alert_context(db, alert_id=alert_id)
    if not ctx:
        return []

    sender = db.execute(
        text(
            """
            SELECT s.supervisor_name, COALESCE(dm.department_name, s.department_name) AS department_name
            FROM public.cohv_supervisor s
            LEFT JOIN public.department_master dm ON dm.department_id = s.department_id
            WHERE s.supervisor_id = :sid
            """
        ),
        {"sid": from_supervisor_id},
    ).mappings().one_or_none()
    sender_label = (
        f"{sender['supervisor_name']} ({sender['department_name']})"
        if sender and sender.get("department_name")
        else (sender["supervisor_name"] if sender else "Supervisor")
    )

    recipients: list[dict[str, str]] = []
    seen_emails: set[str] = set()

    sup_ids = [int(i) for i in (target_supervisor_ids or []) if i]
    if sup_ids:
        sup_rows = db.execute(
            text(
                """
                SELECT supervisor_name AS name, email
                FROM public.cohv_supervisor
                WHERE supervisor_id = ANY(:ids)
                  AND is_active = TRUE
                  AND email IS NOT NULL
                  AND TRIM(email) <> ''
                """
            ),
            {"ids": sup_ids},
        ).mappings().all()
        for r in sup_rows:
            addr = r["email"].strip()
            key = addr.lower()
            if key not in seen_emails:
                seen_emails.add(key)
                recipients.append({
                    "name": r["name"] or "Supervisor",
                    "email": addr,
                    "url": _portal_url("/supervisor-approvals?seg=alerts&filter=received"),
                })

    admin_ids = [int(i) for i in (target_admin_ids or []) if i]
    if admin_ids:
        adm_rows = db.execute(
            text(
                """
                SELECT a.account_name AS name, a.email, rm.role_code
                FROM public.master_admin_account a
                JOIN public.role_master rm ON rm.role_id = a.role_id
                WHERE a.admin_id = ANY(:ids)
                  AND a.is_active = TRUE
                  AND a.email IS NOT NULL
                  AND TRIM(a.email) <> ''
                """
            ),
            {"ids": admin_ids},
        ).mappings().all()
        for r in adm_rows:
            addr = r["email"].strip()
            key = addr.lower()
            if key not in seen_emails:
                seen_emails.add(key)
                role_path = "/district-approvals?seg=alerts" if r["role_code"] == "DISTRICT_ADMIN" else "/state-approvals?seg=alerts"
                recipients.append({
                    "name": r["name"] or "Nodal Officer",
                    "email": addr,
                    "url": _portal_url(role_path),
                })

    if not recipients:
        return []

    esc_label = _ESCALATION_LABELS.get(escalation_type, escalation_type)
    raised_at = _format_ist(ctx.get("captured_at") or ctx.get("created_at"))
    volunteer_label = " · ".join(p for p in (ctx.get("volunteer_name"), ctx.get("volunteer_code")) if p) or "—"
    rows = [
        ("Alert Code", ctx["alert_code"]),
        ("Alert Type", ctx["alert_name"]),
        ("Severity", ctx["severity"]),
        ("Raised At", raised_at),
        ("Escalation Type", esc_label),
        ("Escalated By", sender_label),
        ("Volunteer", volunteer_label),
        ("Location", _join_location(ctx)),
        ("Remarks", (remarks or "").strip() or "—"),
        ("Description", ctx.get("description") or "—"),
    ]
    subject = f"[SETU Escalated Alert] {ctx['alert_code']} – {esc_label} ({ctx['severity']})"

    payloads: list[dict[str, str]] = []
    for rec in recipients:
        html_body, text_body = _render_alert_email(
            heading="Alert Escalated to You",
            intro=f"{sender_label} has escalated an alert to you for review and action.",
            recipient_name=rec["name"],
            rows=rows,
            cta_label="View Escalated Alert",
            cta_url=rec["url"],
        )
        payloads.append({
            "to": rec["email"],
            "subject": subject,
            "html_body": html_body,
            "text_body": text_body,
            "tag": f"{ctx['alert_code']}:{escalation_type}",
        })
    return payloads


def dispatch_alert_emails(payloads: list[dict[str, str]]) -> None:
    """Send prepared alert emails via SMTP. Safe to run in BackgroundTasks."""
    if not payloads:
        return
    if not mailer.is_configured():
        logger.info("SMTP not configured; skipped %d alert email(s).", len(payloads))
        return

    for item in payloads:
        try:
            mailer.send_email(
                to=item["to"],
                subject=item["subject"],
                html_body=item["html_body"],
                text_body=item["text_body"],
            )
            logger.info("Alert email sent (%s) to %s", item.get("tag", "alert"), item["to"])
        except Exception as exc:  # noqa: BLE001 - never crash background worker
            logger.warning(
                "Alert email failed (%s) to %s: %s",
                item.get("tag", "alert"),
                item["to"],
                exc,
            )
