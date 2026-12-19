"""Legacy media URL adapters and upload mount registration."""
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import FileResponse
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.config.settings import settings
from app.database.session import get_db
from app.common.attachments import sanitize_filename
from app.common.attachment_routes import UploadFiles, authorize_upload_path, get_attachment_actor, get_attachment

router = APIRouter()

def mount_uploads(app):
    settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    app.mount("/uploads", UploadFiles(directory=settings.UPLOAD_DIR), name="uploads")
    app.mount("/api/uploads", UploadFiles(directory=settings.UPLOAD_DIR), name="api_uploads")

    # Direct mounts for entity upload subdirectories (e.g. /awareness, /api/awareness, etc.)
    for subdir in [
        "awareness",
        "samples",
        "success_stories",
        "training_imparted",
        "training_attended",
    ]:
        target_dir = settings.UPLOAD_DIR / subdir
        target_dir.mkdir(parents=True, exist_ok=True)
        app.mount(f"/{subdir}", UploadFiles(directory=target_dir, folder=subdir), name=f"{subdir}_static")
        app.mount(f"/api/{subdir}", UploadFiles(directory=target_dir, folder=subdir), name=f"api_{subdir}_static")

    # Mount non-api root paths for events, referrals, volunteers
    for subdir in ["events", "referrals", "volunteers"]:
        target_dir = settings.UPLOAD_DIR / subdir
        target_dir.mkdir(parents=True, exist_ok=True)
        app.mount(f"/{subdir}", UploadFiles(directory=target_dir, folder=subdir), name=f"{subdir}_static")
        app.mount(f"/static/{subdir}", UploadFiles(directory=target_dir, folder=subdir), name=f"static_{subdir}_static")
        app.mount(f"/static/uploads/{subdir}", UploadFiles(directory=target_dir, folder=subdir), name=f"static_uploads_{subdir}_static")
        app.mount(f"/media/{subdir}", UploadFiles(directory=target_dir, folder=subdir), name=f"media_{subdir}_static")
        app.mount(f"/backend/uploads/{subdir}", UploadFiles(directory=target_dir, folder=subdir), name=f"backend_uploads_{subdir}_static")

# Media handlers for /api/events, /api/referrals, /api/volunteers nested files
@router.get("/api/events/{code}/{filename}", include_in_schema=False)
def serve_event_media(code: str, filename: str, request: Request, db: Session = Depends(get_db)):
    file_path = (settings.UPLOAD_DIR / "events" / sanitize_filename(code).replace(".", "_") / sanitize_filename(filename)).resolve()
    if not str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())) or not file_path.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    authorize_upload_path(request, db, file_path.relative_to(settings.UPLOAD_DIR.resolve()).as_posix())
    return FileResponse(file_path, headers={"Cache-Control": "private, no-store"})

@router.get("/api/referrals/{code}/{filename}", include_in_schema=False)
def serve_referral_media(code: str, filename: str, request: Request, db: Session = Depends(get_db)):
    file_path = (settings.UPLOAD_DIR / "referrals" / sanitize_filename(code).replace(".", "_") / sanitize_filename(filename)).resolve()
    if not str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())) or not file_path.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    authorize_upload_path(request, db, file_path.relative_to(settings.UPLOAD_DIR.resolve()).as_posix())
    return FileResponse(file_path, headers={"Cache-Control": "private, no-store"})

def _find_volunteer_file(filename: str, code: str | None = None) -> Path | None:
    vol_dir = settings.UPLOAD_DIR / "volunteers"
    base_dir = (vol_dir / sanitize_filename(code).replace(".", "_")) if code else vol_dir
    target = (base_dir / sanitize_filename(filename)).resolve()
    if str(target).startswith(str(settings.UPLOAD_DIR.resolve())) and target.is_file():
        return target
    
    # Extension fallback: if client requested .png but disk has .jpg / .jpeg / .webp
    stem = Path(filename).stem
    for ext in [".jpg", ".jpeg", ".png", ".webp"]:
        alt = (base_dir / f"{stem}{ext}").resolve()
        if str(alt).startswith(str(settings.UPLOAD_DIR.resolve())) and alt.is_file():
            return alt
    return None

@router.get("/api/volunteers/{filename:path}", include_in_schema=False)
@router.get("/api/volunteers/{code}/{filename:path}", include_in_schema=False)
def serve_volunteer_media(filename: str, code: str | None = None):
    if not any(filename.lower().endswith(ext) for ext in [".jpg", ".jpeg", ".png", ".webp", ".gif"]):
        raise HTTPException(status_code=404, detail="File not found")
    file_path = _find_volunteer_file(filename, code)
    if not file_path:
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path)

@router.get("/api/samples/{code}/{filename}", include_in_schema=False)
@router.get("/samples/{code}/{filename}", include_in_schema=False)
@router.get("/api/sample-support/{code}/{filename}", include_in_schema=False)
@router.get("/sample-support/{code}/{filename}", include_in_schema=False)
def serve_sample_media(code: str, filename: str, request: Request, db: Session = Depends(get_db)):
    clean_code = sanitize_filename(code).replace(".", "_")
    clean_fname = sanitize_filename(filename)
    file_path = (settings.UPLOAD_DIR / "samples" / clean_code / clean_fname).resolve()
    if file_path.is_file() and str(file_path).startswith(str(settings.UPLOAD_DIR.resolve())):
        authorize_upload_path(request, db, file_path.relative_to(settings.UPLOAD_DIR.resolve()).as_posix())
        return FileResponse(file_path, headers={"Cache-Control": "private, no-store"})

    # Fallback: check if filename is an original uploaded file name
    try:
        row = db.execute(
            text("""
                SELECT a.storage_path
                FROM public.attachment a
                JOIN public.sample_support s ON s.sample_id = a.entity_id
                WHERE a.entity_type = 'SAMPLE_SUPPORT'
                  AND s.sample_code = :code
                  AND a.file_name = :fname
                LIMIT 1
            """),
            {"code": code, "fname": filename}
        ).mappings().one_or_none()
        if row and row["storage_path"]:
            alt_path = (settings.UPLOAD_DIR / row["storage_path"]).resolve()
            if alt_path.is_file() and str(alt_path).startswith(str(settings.UPLOAD_DIR.resolve())):
                authorize_upload_path(request, db, alt_path.relative_to(settings.UPLOAD_DIR.resolve()).as_posix())
                return FileResponse(alt_path, headers={"Cache-Control": "private, no-store"})
    except HTTPException:
        raise
    except Exception:
        pass

    raise HTTPException(status_code=404, detail="File not found")

@router.get("/api/api/attachments/{attachment_id}", include_in_schema=False)
@router.get("/api/api/attachments/{attachment_id}/download", include_in_schema=False)
def serve_double_api_attachment(
    attachment_id: int,
    actor: dict | None = Depends(get_attachment_actor),
    db: Session = Depends(get_db),
):
    return get_attachment(attachment_id=attachment_id, actor=actor, db=db)
