from typing import Annotated, Any

from fastapi import APIRouter, Depends, File, Form, HTTPException, Path, Query, Request, UploadFile, status
from fastapi.exceptions import RequestValidationError
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.database.session import get_db
from app.auth.dependencies import get_current_volunteer_id
from app.cohv_module.volunteers.schemas import (
    LoginHistoryResponse,
    VolunteerCodePreviewResponse,
    VolunteerProfileResponse,
    VolunteerProfileUpdate,
    VolunteerRegistrationForm,
    VolunteerRegistrationRequest,
    VolunteerRegistrationResponse,
    VolunteerSummaryResponse,
)
from app.cohv_module.volunteers import service, vol_reports
from app.cohv_module.volunteers.service import (
    get_volunteer_profile,
    preview_volunteer_code,
    register_volunteer,
)
from app.common import mailer
from datetime import datetime as _dt
from pydantic import BaseModel, Field

_bearer = HTTPBearer(auto_error=False)

router = APIRouter(
    prefix="/api/volunteers",
    tags=["Volunteers"],
)

singular_router = APIRouter(
    prefix="/api/volunteer",
    include_in_schema=False,
)


# Both endpoints take the registration form as multipart/form-data, so the
# app can post the same form to either one (preview simply has no photo).


import logging

logger = logging.getLogger(__name__)


@router.post(
    "/preview-id",
    response_model=VolunteerCodePreviewResponse,
)
@singular_router.post(
    "/preview-id",
    response_model=VolunteerCodePreviewResponse,
    include_in_schema=False,
)
def preview_id(
    data: Annotated[VolunteerRegistrationRequest, Form(media_type="multipart/form-data")],
    db: Session = Depends(get_db),
):
    try:
        code = preview_volunteer_code(db, data)
    except HTTPException as exc:
        logger.warning("Volunteer preview-id rejected: status=%s, detail=%s", exc.status_code, exc.detail)
        raise

    return {
        "message": "Volunteer ID preview generated successfully.",
        "volunteer_code_preview": code,
    }


@router.post(
    "/register",
    response_model=VolunteerRegistrationResponse,
    status_code=status.HTTP_201_CREATED,
)
@singular_router.post(
    "/register",
    response_model=VolunteerRegistrationResponse,
    status_code=status.HTTP_201_CREATED,
    include_in_schema=False,
)
def create_volunteer(
    # multipart, not urlencoded: it carries a file, and Swagger only offers
    # a file picker for multipart bodies.
    data: Annotated[VolunteerRegistrationForm, Form(media_type="multipart/form-data")],
    db: Session = Depends(get_db),
):
    """Volunteer Registration: every form field plus the profile photograph,
    in one multipart/form-data request."""
    try:
        volunteer = register_volunteer(db, data, data.photo)
    except HTTPException as exc:
        logger.warning("Volunteer registration rejected: status=%s, detail=%s", exc.status_code, exc.detail)
        raise

    return {
        "message": "Registration submitted. Awaiting supervisor approval.",
        "volunteer_id": volunteer.volunteer_id,
        "volunteer_code": volunteer.volunteer_code,
        "status": volunteer.status,
        "institution_name": volunteer.institution_name,
        "photo_path": volunteer.photo_path,
    }


@router.get(
    "/me",
    response_model=VolunteerProfileResponse,
)
@singular_router.get(
    "/me",
    response_model=VolunteerProfileResponse,
    include_in_schema=False,
)
def get_my_profile(
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Get the full profile of the currently signed-in volunteer."""
    profile = get_volunteer_profile(db, volunteer_id=volunteer_id)
    return {
        "success": True,
        "message": "Volunteer profile fetched successfully",
        "data": profile,
        **profile,
    }


@router.get(
    "/profile",
    response_model=VolunteerProfileResponse,
)
@singular_router.get(
    "/profile",
    response_model=VolunteerProfileResponse,
    include_in_schema=False,
)
def get_profile(
    volunteer_id: int | None = Query(default=None, gt=0, description="Volunteer ID"),
    volunteer_code: str | None = Query(default=None, description="Volunteer code (e.g. COHV-26-0001)"),
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
):
    """Get a volunteer profile by ID, code, or from the bearer session token."""
    resolved_id = None
    if credentials:
        claims = decode_access_token(credentials.credentials)
        if not claims or "sub" not in claims:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Session expired or invalid token. Please sign in again.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        try:
            resolved_id = int(claims["sub"])
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid session token.",
                headers={"WWW-Authenticate": "Bearer"},
            )
    elif volunteer_id:
        resolved_id = volunteer_id

    if resolved_id is None and not volunteer_code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide a volunteer_id, volunteer_code, or sign in.",
        )

    profile = get_volunteer_profile(db, volunteer_id=resolved_id, volunteer_code=volunteer_code)
    return {
        "success": True,
        "message": "Volunteer profile fetched successfully",
        "data": profile,
        **profile,
    }


@router.get(
    "/login-history",
    response_model=LoginHistoryResponse,
    status_code=status.HTTP_200_OK,
)
@singular_router.get(
    "/login-history",
    response_model=LoginHistoryResponse,
    status_code=status.HTTP_200_OK,
    include_in_schema=False,
)
def get_volunteer_login_history(
    volunteer_id: str | None = Query(
        default=None,
        description="Volunteer ID (integer) or Volunteer Code (e.g. COHV-26-0017)",
    ),
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
):
    """Fetch login history for a volunteer by ID or volunteer code."""
    resolved_id = None
    resolved_code = None

    if credentials:
        claims = decode_access_token(credentials.credentials)
        if not claims or "sub" not in claims:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Session expired or invalid token. Please sign in again.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        try:
            resolved_id = int(claims["sub"])
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid session token.",
                headers={"WWW-Authenticate": "Bearer"},
            )
    elif volunteer_id:
        v_str = str(volunteer_id).strip()
        if v_str.isdigit():
            resolved_id = int(v_str)
        else:
            resolved_code = v_str

    if resolved_id is None and not resolved_code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide a volunteer_id/volunteer_code or sign in.",
        )

    history = service.get_login_history(
        db,
        volunteer_id=resolved_id,
        volunteer_code=resolved_code,
    )
    return {
        "success": True,
        "message": "Login history fetched successfully",
        "data": history,
    }


@router.get(
    "/me/summary",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
)
@singular_router.get(
    "/me/summary",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
    include_in_schema=False,
)
def get_my_summary(
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Get performance KPI summary for the currently signed-in volunteer."""
    summary = service.get_volunteer_summary(db, volunteer_id=volunteer_id)
    return {
        "success": True,
        "message": "Volunteer summary fetched successfully",
        "data": summary,
    }


@router.get(
    "/summary",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
)
@singular_router.get(
    "/summary",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
    include_in_schema=False,
)
def get_volunteer_summary_endpoint(
    volunteer_id: str | None = Query(
        default=None,
        description="Volunteer ID (integer) or Volunteer Code (e.g. COHV-26-0017)",
    ),
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
):
    """Fetch performance KPI summary for a volunteer by ID, code, or session token."""
    resolved_id = None
    resolved_code = None

    if credentials:
        claims = decode_access_token(credentials.credentials)
        if not claims or "sub" not in claims:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Session expired or invalid token. Please sign in again.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        try:
            resolved_id = int(claims["sub"])
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid session token.",
                headers={"WWW-Authenticate": "Bearer"},
            )
    elif volunteer_id:
        v_str = str(volunteer_id).strip()
        if v_str.isdigit():
            resolved_id = int(v_str)
        else:
            resolved_code = v_str

    if resolved_id is None and not resolved_code:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required. Please provide a volunteer_id/volunteer_code or sign in.",
        )

    summary = service.get_volunteer_summary(
        db,
        volunteer_id=resolved_id,
        volunteer_code=resolved_code,
    )
    return {
        "success": True,
        "message": "Volunteer summary fetched successfully",
        "data": summary,
    }


@router.get(
    "/summary/{volunteer_id}",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
)
@singular_router.get(
    "/summary/{volunteer_id}",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
    include_in_schema=False,
)
def get_volunteer_summary_by_subpath(
    volunteer_id: str = Path(..., description="The volunteer ID (integer) or code (e.g. COHV-26-0017)"),
    db: Session = Depends(get_db),
):
    """Fetch performance KPI summary for a volunteer by path ID or volunteer code (e.g. /summary/50)."""
    resolved_id = None
    resolved_code = None
    v_str = str(volunteer_id).strip()
    if v_str.isdigit():
        resolved_id = int(v_str)
    else:
        resolved_code = v_str

    summary = service.get_volunteer_summary(
        db,
        volunteer_id=resolved_id,
        volunteer_code=resolved_code,
    )
    return {
        "success": True,
        "message": "Volunteer summary fetched successfully",
        "data": summary,
    }


@router.get(
    "/{volunteer_id}",
    response_model=VolunteerProfileResponse,
)
@singular_router.get(
    "/{volunteer_id}",
    response_model=VolunteerProfileResponse,
    include_in_schema=False,
)
def get_volunteer_by_id(
    volunteer_id: int = Path(..., gt=0, description="The volunteer ID"),
    db: Session = Depends(get_db),
):
    """Get volunteer profile by ID."""
    profile = get_volunteer_profile(db, volunteer_id=volunteer_id)
    return {
        "success": True,
        "message": "Volunteer profile fetched successfully",
        "data": profile,
        **profile,
    }


@router.get(
    "/{volunteer_id}/summary",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
)
@singular_router.get(
    "/{volunteer_id}/summary",
    response_model=VolunteerSummaryResponse,
    status_code=status.HTTP_200_OK,
    include_in_schema=False,
)
def get_volunteer_summary_by_id(
    volunteer_id: int = Path(..., gt=0, description="The volunteer ID"),
    db: Session = Depends(get_db),
):
    """Fetch performance KPI summary for a volunteer by path ID."""
    summary = service.get_volunteer_summary(db, volunteer_id=volunteer_id)
    return {
        "success": True,
        "message": "Volunteer summary fetched successfully",
        "data": summary,
    }


async def _parse_profile_update(request: Request) -> tuple[dict[str, Any], Any]:
    content_type = request.headers.get("content-type", "").lower()
    photo = None
    fields: dict[str, Any] = {}

    if "multipart" in content_type or "form-urlencoded" in content_type:
        try:
            form = await request.form()
            for key, value in form.multi_items():
                k = key.strip()
                if k in ("photo", "profile_photo", "image", "file"):
                    if hasattr(value, "filename") and value.filename:
                        photo = value
                    elif isinstance(value, str) and value:
                        photo = value
                else:
                    fields[k] = value
        except Exception as e:
            logger.warning("Failed to parse form in _parse_profile_update: %s", e)
    else:
        try:
            body = await request.json()
            if isinstance(body, dict):
                fields = body
                photo = body.get("photo")
        except Exception:
            try:
                form = await request.form()
                for key, value in form.multi_items():
                    k = key.strip()
                    if k in ("photo", "profile_photo", "image", "file"):
                        if hasattr(value, "filename") and value.filename:
                            photo = value
                        elif isinstance(value, str) and value:
                            photo = value
                    else:
                        fields[k] = value
            except Exception:
                fields = {}

    try:
        validated = VolunteerProfileUpdate.model_validate(fields)
    except ValidationError as exc:
        raise RequestValidationError(errors=exc.errors()) from exc

    payload = validated.model_dump(exclude_unset=True)
    if not photo:
        photo = getattr(validated, "photo", None)

    return payload, photo


@router.put("/profile", response_model=VolunteerProfileResponse)
@singular_router.put("/profile", response_model=VolunteerProfileResponse, include_in_schema=False)
async def update_my_profile(
    request: Request,
    volunteer_id: str | None = Query(default=None, description="Volunteer ID or Volunteer Code (optional if signed in)"),
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
):
    """Update profile of volunteer via token session or explicit volunteer ID/code."""
    resolved_id = None
    if credentials:
        claims = decode_access_token(credentials.credentials)
        if not claims or "sub" not in claims:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Session expired or invalid token. Please sign in again.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        try:
            resolved_id = int(claims["sub"])
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid session token.",
                headers={"WWW-Authenticate": "Bearer"},
            )
    elif volunteer_id:
        v_str = str(volunteer_id).strip()
        if v_str.isdigit():
            resolved_id = int(v_str)
        else:
            profile = service.get_volunteer_profile(db, volunteer_code=v_str)
            if profile:
                resolved_id = profile["volunteer_id"]

    if resolved_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide a valid volunteer_id / volunteer_code or sign in.",
        )

    payload, photo = await _parse_profile_update(request)
    profile = service.edit_volunteer_profile(
        db=db,
        volunteer_id=resolved_id,
        data=payload,
        photo=photo,
    )
    return {
        "success": True,
        "message": "Volunteer profile updated successfully",
        "data": profile,
        **profile,
    }


@router.put("/{volunteer_id}", response_model=VolunteerProfileResponse)
@singular_router.put("/{volunteer_id}", response_model=VolunteerProfileResponse, include_in_schema=False)
async def update_volunteer_profile_by_id(
    request: Request,
    volunteer_id: int = Path(..., gt=0, description="The volunteer ID to update"),
    db: Session = Depends(get_db),
):
    """Update volunteer profile by volunteer ID."""
    payload, photo = await _parse_profile_update(request)
    profile = service.edit_volunteer_profile(
        db=db,
        volunteer_id=volunteer_id,
        data=payload,
        photo=photo,
    )
    return {
        "success": True,
        "message": "Volunteer profile updated successfully",
        "data": profile,
        **profile,
    }


@router.post("/photo", response_model=VolunteerProfileResponse)
@singular_router.post("/photo", response_model=VolunteerProfileResponse, include_in_schema=False)
def upload_volunteer_photo(
    photo: UploadFile = File(...),
    volunteer_id: str | None = None,
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
):
    """Upload or update profile picture for volunteer."""
    resolved_id = None
    if credentials:
        claims = decode_access_token(credentials.credentials)
        if not claims or "sub" not in claims:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Session expired or invalid token. Please sign in again.",
                headers={"WWW-Authenticate": "Bearer"},
            )
        try:
            resolved_id = int(claims["sub"])
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid session token.",
                headers={"WWW-Authenticate": "Bearer"},
            )
    elif volunteer_id:
        v_str = str(volunteer_id).strip()
        if v_str.isdigit():
            resolved_id = int(v_str)
        else:
            profile = service.get_volunteer_profile(db, volunteer_code=v_str)
            if profile:
                resolved_id = profile["volunteer_id"]

    if resolved_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide a valid volunteer_id / volunteer_code or sign in.",
        )

    profile = service.edit_volunteer_profile(
        db=db,
        volunteer_id=resolved_id,
        data={},
        photo=photo,
    )
    return {
        "success": True,
        "message": "Volunteer photo updated successfully",
        "data": profile,
        **profile,
    }



# ---------------------------------------------------------------------------
# Volunteer Reports (mobile): per-module report + "Send report on email"
# ---------------------------------------------------------------------------

class SendReportRequest(BaseModel):
    report_type: str = Field(description="event | referral | awareness | sample | "
                             "training_imparted | training_attended | success_story | monthly_summary")
    from_date: str = Field(description="Range start, YYYY-MM-DD")
    to_date: str = Field(description="Range end, YYYY-MM-DD")
    email: str | None = Field(default=None, description="Where to send; defaults to the volunteer's own e-mail")


def _valid_date(s: str) -> str:
    try:
        return _dt.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
                            f"Invalid date '{s}'. Use YYYY-MM-DD.")


@router.get("/me/reports/types")
def my_report_types(volunteer_id: int = Depends(get_current_volunteer_id)):
    """Report types for the mobile Reports screen dropdown."""
    return [{"value": v, "label": vol_reports.REPORT_LABELS[v]} for v in vol_reports.REPORT_TYPES]


@router.get("/me/reports/requests")
def my_report_requests(
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """The volunteer's past report e-mail requests ('Requested' list)."""
    return vol_reports.list_requests(db, volunteer_id)


@router.get("/me/reports/{report_type}")
def my_volunteer_report(
    report_type: str = Path(description="Report type; see /me/reports/types"),
    from_date: str | None = Query(default=None, description="Range start (YYYY-MM-DD)"),
    to_date: str | None = Query(default=None, description="Range end (YYYY-MM-DD)"),
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Preview a single module report (volunteer block + activity + records)
    for the signed-in volunteer, as JSON. The mobile app can render this, or
    use POST /me/reports/send-email to receive it by e-mail."""
    if report_type not in vol_reports.REPORT_TYPES:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
                            f"Invalid report type. Supported: {', '.join(vol_reports.REPORT_TYPES)}")
    if from_date:
        from_date = _valid_date(from_date)
    if to_date:
        to_date = _valid_date(to_date)
    return vol_reports.build_volunteer_report(
        db, volunteer_id=volunteer_id, report_type=report_type,
        from_date=from_date, to_date=to_date,
    )


@router.post("/me/reports/send-email")
def send_report_on_email(
    body: SendReportRequest,
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Generate the chosen module report for the date range and e-mail it to
    the volunteer (HTML + CSV attachments). Tracks the request in
    report_request so it shows in the 'Requested' list."""
    rt = body.report_type
    if rt not in vol_reports.REPORT_TYPES:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
                            f"Invalid report type. Supported: {', '.join(vol_reports.REPORT_TYPES)}")
    from_date = _valid_date(body.from_date)
    to_date = _valid_date(body.to_date)
    if to_date < from_date:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
                            "To date cannot be earlier than From date.")

    data = vol_reports.build_volunteer_report(
        db, volunteer_id=volunteer_id, report_type=rt,
        from_date=from_date, to_date=to_date,
    )
    to_email = (body.email or data["volunteer"].get("email") or "").strip()
    if not to_email:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
                            "No e-mail address available. Provide one or set it on your profile.")

    req = vol_reports.create_request(
        db, volunteer_id=volunteer_id, report_type=rt,
        from_date=from_date, to_date=to_date, email=to_email,
    )

    try:
        html_body, text_body = vol_reports.render_email_body(data)
        base = f"COHV_{rt}_{from_date}_{to_date}"
        subject = f"COHV Report - {data['title']} ({from_date} to {to_date})"

        # Attach PDF + Excel. If a generator library is unavailable, fall back
        # to CSV so the volunteer still receives their report.
        attachments: list[tuple[str, bytes, str]] = []
        pdf_bytes = vol_reports.render_pdf(data)
        if pdf_bytes:
            attachments.append((base + ".pdf", pdf_bytes, "pdf"))
        xlsx_bytes = vol_reports.render_xlsx(data)
        if xlsx_bytes:
            attachments.append((base + ".xlsx", xlsx_bytes,
                                "vnd.openxmlformats-officedocument.spreadsheetml.sheet"))
        if not attachments:
            attachments.append((base + ".csv", vol_reports.render_csv(data), "csv"))

        mailer.send_email(
            to=to_email,
            subject=subject,
            html_body=html_body,
            text_body=text_body,
            attachments=attachments,
        )
    except mailer.MailNotConfigured as e:
        vol_reports.mark_request(db, request_id=req["report_request_id"], status="FAILED", error=str(e))
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE,
                            "E-mail is not configured on the server.")
    except Exception as e:  # noqa: BLE001 - surface SMTP errors to the client
        vol_reports.mark_request(db, request_id=req["report_request_id"], status="FAILED", error=str(e)[:500])
        raise HTTPException(status.HTTP_502_BAD_GATEWAY, f"Could not send e-mail: {e}")

    vol_reports.mark_request(db, request_id=req["report_request_id"], status="SENT")
    return {
        "message": f"Report {req['report_code']} sent to {to_email}.",
        "report_request_id": req["report_request_id"],
        "report_code": req["report_code"],
        "report_type": rt,
        "from_date": from_date,
        "to_date": to_date,
        "email": to_email,
        "status": "SENT",
    }


@router.get("/me/notifications")
def list_my_notifications(
    volunteer_id: int = Depends(get_current_volunteer_id),
    limit: int = Query(default=50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    """Return recent status-update notifications for the signed-in COHV volunteer."""
    from sqlalchemy import text as _text

    unread = db.execute(
        _text("SELECT count(*)::int FROM public.notification WHERE volunteer_id = :vid AND NOT is_read"),
        {"vid": volunteer_id},
    ).scalar_one()
    rows = db.execute(
        _text(
            """
            SELECT notification_id, title, detail, is_read, read_at, created_at
            FROM public.notification
            WHERE volunteer_id = :vid
            ORDER BY created_at DESC, notification_id DESC
            LIMIT :limit
            """
        ),
        {"vid": volunteer_id, "limit": limit},
    ).mappings().all()
    return {"unread_count": unread, "notifications": [dict(r) for r in rows]}


@router.post("/me/notifications/{notification_id}/read")
def mark_notification_read(
    notification_id: int = Path(gt=0),
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Mark a single volunteer notification as read."""
    from sqlalchemy import text as _text

    row = db.execute(
        _text(
            """
            UPDATE public.notification
               SET is_read = TRUE, read_at = COALESCE(read_at, CURRENT_TIMESTAMP)
             WHERE notification_id = :nid AND volunteer_id = :vid
            RETURNING notification_id, is_read, read_at
            """
        ),
        {"nid": notification_id, "vid": volunteer_id},
    ).mappings().one_or_none()
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Notification not found.")
    db.commit()
    return dict(row)


@router.post("/me/notifications/mark-all-read")
def mark_all_notifications_read(
    volunteer_id: int = Depends(get_current_volunteer_id),
    db: Session = Depends(get_db),
):
    """Mark all unread notifications as read for the signed-in volunteer."""
    from sqlalchemy import text as _text

    result = db.execute(
        _text(
            """
            UPDATE public.notification
               SET is_read = TRUE, read_at = CURRENT_TIMESTAMP
             WHERE volunteer_id = :vid AND NOT is_read
            """
        ),
        {"vid": volunteer_id},
    )
    db.commit()
    return {"marked_read": result.rowcount or 0}
