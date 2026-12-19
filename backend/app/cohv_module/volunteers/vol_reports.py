"""Volunteer-side (mobile) per-module reports and the "Send report on email"
flow.

A volunteer picks a Report type + From/To date on the mobile Reports screen.
The report follows the same COHV format as the supervisor reports, but scoped
to the single signed-in volunteer: their profile block on top, their count for
the chosen module, then every record they filled in that period.

Report generation reuses the module SQL defined in
``app.cohv_module.supervisors.reports`` (the queries are keyed by a list of
volunteer ids, so passing ``[volunteer_id]`` scopes them to one volunteer).

Rendering is standard-library only: a styled HTML document (shown in the email
body and attached) plus a CSV that opens in Excel.
"""

from __future__ import annotations

import csv
import html
import io
from datetime import datetime
from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.cohv_module.supervisors import reports as R

REPORT_TYPES = R.REPORT_TYPES
REPORT_LABELS = {
    "event": "Event Report",
    "referral": "Referral",
    "awareness": "Awareness Activity",
    "sample": "Sample Support",
    "training_imparted": "Capacity Building - Training Imparted",
    "training_attended": "Capacity Building - Training Attended",
    "success_story": "Success Story",
    "monthly_summary": "Monthly Summary",
}

GREEN = "#157f3c"


# ---------------------------------------------------------------------------
# Build the report data for one volunteer
# ---------------------------------------------------------------------------

def build_volunteer_report(db: Session, *, volunteer_id: int, report_type: str,
                           from_date: str | None, to_date: str | None) -> dict[str, Any]:
    ids = [volunteer_id]

    prof = db.execute(
        text(
            """
            SELECT v.volunteer_name, v.volunteer_code, v.email,
                   COALESCE(dm.department_name, v.department_name) AS department
            FROM public.volunteer_registration v
            LEFT JOIN public.department_master dm ON dm.department_id = v.department_id
            WHERE v.volunteer_id = :id
            """
        ),
        {"id": volunteer_id},
    ).mappings().first()
    prof = dict(prof) if prof else {}

    data: dict[str, Any] = {
        "report_type": report_type,
        "period": {"from": from_date or "", "to": to_date or ""},
        "volunteer": {
            "name": prof.get("volunteer_name") or "",
            "code": prof.get("volunteer_code") or "",
            "email": prof.get("email") or "",
            "department": prof.get("department") or "",
        },
        "volunteer_columns": R.VOLUNTEER_COLUMNS,
        "volunteers": R._volunteer_details(db, ids),
    }

    if report_type == "monthly_summary":
        summary = R._monthly_summary(db, ids, from_date, to_date)
        data.update({"title": "Monthly Summary", "prefix": "SUM",
                     "columns": summary["columns"], "rows": summary["rows"]})
    else:
        def_ = R._DEFS[report_type]
        rows = R._run_module(db, def_, ids, from_date, to_date)
        data.update({"title": def_["title"], "prefix": def_["prefix"],
                     "columns": def_["columns"], "rows": rows})
    return data


# ---------------------------------------------------------------------------
# Renderers (HTML + CSV), standard library only
# ---------------------------------------------------------------------------

def _volunteer_pairs(data: dict[str, Any]) -> list[tuple[str, str]]:
    """The one volunteer's details as (label, value) pairs, skipping the index
    column, so every renderer can show them as a metadata panel."""
    cols = data.get("volunteer_columns", [])
    rows = data.get("volunteers", [])
    if not rows:
        return []
    row = rows[0]
    pairs: list[tuple[str, str]] = []
    for i, c in enumerate(cols):
        label = str(c).strip()
        if label in ("#", ""):
            continue
        val = row[i] if i < len(row) else ""
        pairs.append((label, "" if val is None else str(val)))
    return pairs


def _table_html(columns: list[str], rows: list[list[str]], empty_msg: str) -> str:
    head = "".join(f"<th>{html.escape(str(c))}</th>" for c in columns)
    if rows:
        body = "".join(
            "<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>"
            for r in rows
        )
    else:
        body = f'<tr><td colspan="{max(1, len(columns))}" class="empty">{html.escape(empty_msg)}</td></tr>'
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def _details_table_html(pairs: list[tuple[str, str]]) -> str:
    """Volunteer details as a metadata panel: two label/value pairs per row."""
    if not pairs:
        return '<table class="details"><tr><td class="empty">No volunteer profile found</td></tr></table>'
    rows_html = []
    for i in range(0, len(pairs), 2):
        chunk = pairs[i:i + 2]
        tds = ""
        for k, val in chunk:
            tds += f'<td class="k">{html.escape(k)}</td><td class="val">{html.escape(val)}</td>'
        if len(chunk) == 1:
            tds += '<td class="k"></td><td class="val"></td>'
        rows_html.append(f"<tr>{tds}</tr>")
    return f'<table class="details">{"".join(rows_html)}</table>'


def render_html(data: dict[str, Any]) -> str:
    v = data.get("volunteer", {})
    p = data.get("period", {})
    gen = datetime.now().strftime("%d %b %Y %H:%M")
    period = f"{p.get('from') or 'All'} to {p.get('to') or 'All'}"
    title = data.get("title", "Report")

    css = (
        "body{font-family:Arial,Helvetica,sans-serif;color:#1e293b;margin:0;padding:0;background:#f8fafc}"
        ".wrap{max-width:1000px;margin:0 auto;background:#fff}"
        f".banner{{background:{GREEN};color:#fff;padding:16px 20px}}"
        ".banner h1{margin:0;font-size:18px}"
        ".banner p{margin:4px 0 0;font-size:12px;opacity:.9}"
        ".meta{padding:12px 20px;font-size:12px;color:#334155;border-bottom:1px solid #e2e8f0}"
        ".meta b{color:#0f172a}"
        f"h2{{color:{GREEN};font-size:14px;margin:20px 20px 8px}}"
        "table{border-collapse:collapse;width:calc(100% - 40px);margin:0 20px 8px;font-size:11px}"
        f"th{{background:{GREEN};color:#fff;text-align:left;padding:6px;border:1px solid #cbd5e1}}"
        "td{padding:6px;border:1px solid #e2e8f0;vertical-align:top}"
        "tbody tr:nth-child(even){background:#f0f8f3}"
        "table.details td{font-size:12px}"
        "table.details td.k{background:#f0f8f3;font-weight:bold;color:#0f172a;width:16%;white-space:nowrap}"
        "table.details td.val{width:34%}"
        ".empty{color:#64748b;text-align:center;font-style:italic}"
        ".foot{padding:16px 20px;font-size:10px;color:#94a3b8}"
    )

    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>{css}</style></head><body><div class="wrap">
<div class="banner"><h1>COHV REPORT &middot; {html.escape(title.upper())}</h1>
<p>One Community One Health Volunteer &middot; National One Health Mission &middot; Government of India</p></div>
<div class="meta"><b>Volunteer:</b> {html.escape(v.get('name',''))} ({html.escape(v.get('code',''))})
&nbsp; | &nbsp; <b>Department:</b> {html.escape(v.get('department',''))}
&nbsp; | &nbsp; <b>Period:</b> {html.escape(period)}
&nbsp; | &nbsp; <b>Generated:</b> {html.escape(gen)}</div>
<h2>Volunteer and reporting period</h2>
{_details_table_html(_volunteer_pairs(data))}
<h2>{html.escape(title)} records ({len(data.get('rows', []))})</h2>
{_table_html(data.get('columns', []), data.get('rows', []), 'No records in this period')}
<div class="foot">National One Health Mission Surveillance Portal &middot; Official Document</div>
</div></body></html>"""


def render_csv(data: dict[str, Any]) -> bytes:
    v = data.get("volunteer", {})
    p = data.get("period", {})
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow([f"COHV REPORT - {data.get('title','')}"])
    w.writerow(["Volunteer", v.get("name", ""), "COHV ID", v.get("code", "")])
    w.writerow(["Department", v.get("department", "")])
    w.writerow(["Period From", p.get("from") or "All", "Period To", p.get("to") or "All"])
    w.writerow(["Generated On", datetime.now().strftime("%Y-%m-%d %H:%M")])
    w.writerow([])
    w.writerow(["VOLUNTEER AND REPORTING PERIOD"])
    for k, val in _volunteer_pairs(data):
        w.writerow([k, val])
    w.writerow([])
    w.writerow([f"{str(data.get('title','')).upper()} RECORDS"])
    w.writerow(data.get("columns", []))
    for r in data.get("rows", []):
        w.writerow(r)
    return ("﻿" + buf.getvalue()).encode("utf-8")


def render_email_body(data: dict[str, Any]) -> tuple[str, str]:
    """A short e-mail body (not the full report — that is attached)."""
    v = data.get("volunteer", {})
    p = data.get("period", {})
    name = v.get("name") or "Volunteer"
    code = v.get("code") or ""
    title = data.get("title", "report")
    # avoid "the Event Report report" — the template already adds "report"
    title = title[:-7] if title.endswith(" Report") else title
    from_date = p.get("from") or "All"
    to_date = p.get("to") or "All"

    text_body = (
        f"Dear {name},\n\n"
        f"Please find attached the {title} report for Volunteer ID {code} "
        f"for the period {from_date} to {to_date}.\n\n"
        f"Regards,\nSETU Team"
    )
    html_body = (
        f'<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#1e293b">'
        f"<p>Dear <b>{html.escape(name)}</b>,</p>"
        f"<p>Please find attached the <b>{html.escape(title)}</b> report for Volunteer ID "
        f"<b>{html.escape(code)}</b> for the period <b>{html.escape(str(from_date))}</b> "
        f"to <b>{html.escape(str(to_date))}</b>.</p>"
        f'<p style="margin-top:18px">Regards,<br><b style="color:{GREEN}">SETU Team</b></p>'
        f"</div>"
    )
    return html_body, text_body


def render_pdf(data: dict[str, Any]) -> bytes | None:
    """Full report as a PDF (reportlab). Returns None if reportlab is absent."""
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.units import mm
        from reportlab.platypus import (Paragraph, SimpleDocTemplate, Spacer,
                                        Table, TableStyle)
    except ImportError:
        return None

    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=landscape(A4), leftMargin=10 * mm,
                            rightMargin=10 * mm, topMargin=10 * mm, bottomMargin=10 * mm)
    green = colors.HexColor(GREEN)
    cell = ParagraphStyle("cell", fontName="Helvetica", fontSize=6.5, leading=8)
    hcell = ParagraphStyle("hcell", fontName="Helvetica-Bold", fontSize=6.5, leading=8,
                           textColor=colors.white)
    title_style = ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=14,
                                 leading=16, textColor=colors.white)
    sub_style = ParagraphStyle("s", fontSize=8, textColor=colors.white, leading=10)
    h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11, textColor=green,
                        spaceBefore=10, spaceAfter=4)
    meta_style = ParagraphStyle("m", fontSize=8, leading=11)
    kv = ParagraphStyle("kv", fontName="Helvetica", fontSize=8.5, leading=11)

    v = data.get("volunteer", {})
    p = data.get("period", {})
    story: list[Any] = []

    banner = Table(
        [[Paragraph(f"COHV REPORT &middot; {html.escape(data.get('title','').upper())}", title_style)],
         [Paragraph("One Community One Health Volunteer &middot; National One Health Mission &middot; Government of India", sub_style)]],
        colWidths=[doc.width],
    )
    banner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), green),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (0, 0), 6), ("BOTTOMPADDING", (-1, -1), (-1, -1), 6),
    ]))
    story.append(banner)
    story.append(Spacer(1, 6))
    meta = (f"<b>Volunteer:</b> {html.escape(v.get('name',''))} ({html.escape(v.get('code',''))}) "
            f"&nbsp;|&nbsp; <b>Department:</b> {html.escape(v.get('department',''))} "
            f"&nbsp;|&nbsp; <b>Period:</b> {html.escape(str(p.get('from') or 'All'))} to {html.escape(str(p.get('to') or 'All'))}")
    story.append(Paragraph(meta, meta_style))

    def make_table(cols: list[str], rows: list[list[str]], empty: str):
        ncol = max(1, len(cols))
        header = [Paragraph(str(c), hcell) for c in cols]
        if rows:
            body = [[Paragraph(html.escape(str(c)), cell) for c in r] for r in rows]
        else:
            body = [[Paragraph(empty, cell)] + [Paragraph("", cell) for _ in range(ncol - 1)]]
        t = Table([header] + body, repeatRows=1, colWidths=[doc.width / ncol] * ncol)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), green),
            ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#cbd5e1")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f0f8f3")]),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]))
        return t

    def details_table(pairs: list[tuple[str, str]]):
        if not pairs:
            return make_table(["Volunteer"], [], "No volunteer profile")
        drows = []
        for i in range(0, len(pairs), 2):
            chunk = pairs[i:i + 2]
            cells: list[Any] = []
            for k, val in chunk:
                cells.append(Paragraph(f"<b>{html.escape(k)}</b>", kv))
                cells.append(Paragraph(html.escape(val), kv))
            while len(cells) < 4:
                cells.append(Paragraph("", kv))
            drows.append(cells)
        t = Table(drows, colWidths=[doc.width * 0.17, doc.width * 0.33,
                                    doc.width * 0.17, doc.width * 0.33])
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#cbd5e1")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#f0f8f3")),
            ("BACKGROUND", (2, 0), (2, -1), colors.HexColor("#f0f8f3")),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        return t

    story.append(Paragraph("Volunteer and reporting period", h2))
    story.append(details_table(_volunteer_pairs(data)))
    story.append(Paragraph(f"{data.get('title','')} records ({len(data.get('rows', []))})", h2))
    story.append(make_table(data.get("columns", []), data.get("rows", []), "No records in this period"))

    doc.build(story)
    return buf.getvalue()


def render_xlsx(data: dict[str, Any]) -> bytes | None:
    """Full report as a real .xlsx (openpyxl). Returns None if openpyxl absent."""
    try:
        import openpyxl
        from openpyxl.styles import Font, PatternFill
    except ImportError:
        return None

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Report"
    hexgreen = "FF" + GREEN.lstrip("#").upper()
    white_bold = Font(bold=True, color="FFFFFFFF")
    green_bold = Font(bold=True, color=hexgreen)
    fill = PatternFill("solid", fgColor=hexgreen)

    v = data.get("volunteer", {})
    p = data.get("period", {})
    r = 1
    ws.cell(r, 1, f"COHV REPORT - {data.get('title','')}").font = Font(bold=True, size=14, color=hexgreen); r += 1
    ws.cell(r, 1, "Volunteer"); ws.cell(r, 2, v.get("name", "")); ws.cell(r, 3, "COHV ID"); ws.cell(r, 4, v.get("code", "")); r += 1
    ws.cell(r, 1, "Department"); ws.cell(r, 2, v.get("department", "")); r += 1
    ws.cell(r, 1, "Period"); ws.cell(r, 2, f"{p.get('from') or 'All'} to {p.get('to') or 'All'}"); r += 1
    r += 1

    def section(title: str, cols: list[str], rows: list[list[str]]):
        nonlocal r
        ws.cell(r, 1, title).font = green_bold; r += 1
        for j, c in enumerate(cols, 1):
            c2 = ws.cell(r, j, c); c2.font = white_bold; c2.fill = fill
        r += 1
        for row in rows:
            for j, val in enumerate(row, 1):
                ws.cell(r, j, val)
            r += 1
        r += 1

    ws.cell(r, 1, "VOLUNTEER AND REPORTING PERIOD").font = green_bold
    r += 1
    kv_fill = PatternFill("solid", fgColor="FFF0F8F3")
    for k, val in _volunteer_pairs(data):
        kc = ws.cell(r, 1, k); kc.font = Font(bold=True); kc.fill = kv_fill
        ws.cell(r, 2, val)
        r += 1
    r += 1
    section(f"{str(data.get('title','')).upper()} RECORDS", data.get("columns", []), data.get("rows", []))

    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


# ---------------------------------------------------------------------------
# report_request tracking
# ---------------------------------------------------------------------------

def create_request(db: Session, *, volunteer_id: int, report_type: str,
                   from_date: str, to_date: str, email: str) -> dict[str, Any]:
    row = db.execute(
        text(
            """
            INSERT INTO public.report_request
                (volunteer_id, report_type, from_date, to_date, email, status)
            VALUES (:vid, :rt, :from_date, :to_date, :email, 'QUEUED')
            RETURNING report_request_id, report_code, status
            """
        ),
        {"vid": volunteer_id, "rt": report_type, "from_date": from_date,
         "to_date": to_date, "email": email},
    ).mappings().one()
    db.commit()
    return dict(row)


def mark_request(db: Session, *, request_id: int, status: str,
                 error: str | None = None) -> None:
    db.execute(
        text(
            """
            UPDATE public.report_request
               SET status = :status,
                   attempts = attempts + 1,
                   sent_at = CASE WHEN :sent THEN CURRENT_TIMESTAMP ELSE sent_at END,
                   error_message = :error,
                   updated_at = CURRENT_TIMESTAMP
             WHERE report_request_id = :id
            """
        ),
        {"status": status, "sent": (status == "SENT"), "error": (error or None), "id": request_id},
    )
    db.commit()


def list_requests(db: Session, volunteer_id: int, limit: int = 20) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT report_request_id, report_code, report_type,
                   from_date, to_date, email, status, sent_at, error_message, created_at
            FROM public.report_request
            WHERE volunteer_id = :vid
            ORDER BY report_request_id DESC
            LIMIT :limit
            """
        ),
        {"vid": volunteer_id, "limit": limit},
    ).mappings().all()
    out = []
    for r in rows:
        d = dict(r)
        d["report_label"] = REPORT_LABELS.get(d.get("report_type") or "", d.get("report_type") or "")
        out.append(d)
    return out
