"""Attachment endpoints.

Provides secure, authenticated viewing and downloading of uploaded files:
photos, videos, and documents.
Enforces role-based authorization, supports token in header or query parameter,
and allows subresource streaming (img/video tags) without throwing 401 Unauthorized.
"""

from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Path as FastApiPath, Query, Request, Response, status
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.common.authorization import check_supervisor_jurisdiction
from app.common.thumbnails import ensure_thumbnail
from app.config.settings import settings
from app.database.session import get_db
from app.auth.dependencies import get_current_actor, get_current_volunteer_id

_bearer = HTTPBearer(auto_error=False)


def get_attachment_actor(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
) -> dict | None:
    app = request.app
    if get_current_actor in app.dependency_overrides:
        return app.dependency_overrides[get_current_actor]()
    if get_current_volunteer_id in app.dependency_overrides:
        return {"role": "COHV", "volunteer_id": app.dependency_overrides[get_current_volunteer_id]()}
    if credentials and credentials.credentials:
        return get_current_actor(credentials=credentials, db=db, request=request)
    token = request.query_params.get("token") or request.query_params.get("t")
    if token:
        return get_current_actor(
            credentials=HTTPAuthorizationCredentials(scheme="Bearer", credentials=token), db=db, request=request
        )
    return None


def authorize_attachment(db: Session, actor: dict | None, row) -> None:
    public_story = row["entity_type"] == "SUCCESS_STORY"
    if actor is None:
        if not public_story:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Sign in to access this attachment.")
        return

    role = actor.get("role")
    if role == "SUPERVISOR" and not check_supervisor_jurisdiction(
        db, actor["supervisor_id"], row["volunteer_id"]
    ):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Attachment belongs to a volunteer outside your team.")
    if role == "COHV" and not public_story and row["volunteer_id"] != actor.get("volunteer_id"):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "You are not authorized to access this attachment.")


PRIVATE_UPLOAD_FOLDERS = frozenset({
    "events", "referrals", "awareness", "samples", "training_imparted", "training_attended",
})


def authorize_upload_path(request: Request, db: Session, storage_path: str) -> None:
    """Apply attachment ownership checks to legacy links for private files."""
    scheme, _, token = request.headers.get("Authorization", "").partition(" ")
    credentials = HTTPAuthorizationCredentials(scheme=scheme, credentials=token) if (
        scheme.lower() == "bearer" and token
    ) else None
    actor = get_attachment_actor(request, credentials, db)
    if actor is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Sign in to access this attachment.")

    row = db.execute(
        text("""
            SELECT volunteer_id, entity_type
            FROM public.attachment
            WHERE storage_path = :path AND COALESCE(is_deleted, FALSE) = FALSE
            ORDER BY attachment_id DESC LIMIT 1
        """),
        {"path": storage_path},
    ).mappings().one_or_none()
    if row is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Attachment not found.")
    authorize_attachment(db, actor, row)


class UploadFiles(StaticFiles):
    def __init__(self, *, directory: Path, folder: str = ""):
        super().__init__(directory=directory)
        self.folder = folder

    async def get_response(self, path: str, scope):
        relative = Path(self.folder, path)
        private = bool(relative.parts and relative.parts[0].lower() in PRIVATE_UPLOAD_FOLDERS)
        if private:
            await run_in_threadpool(self._authorize, Request(scope), relative.as_posix())
        response = await super().get_response(path, scope)
        if private:
            response.headers["Cache-Control"] = "private, no-store"
        return response

    @staticmethod
    def _authorize(request: Request, storage_path: str) -> None:
        from app.database.session import SessionLocal

        with SessionLocal() as db:
            authorize_upload_path(request, db, storage_path)


router = APIRouter(
    prefix="/api/attachments",
    tags=["Attachments"],
)


@router.get(
    "/{attachment_id}",
    summary="View an attachment (inline streaming)",
)
@router.get(
    "/api/attachments/{attachment_id}",
    include_in_schema=False,
)
def get_attachment(
    request: Request,
    attachment_id: int = FastApiPath(..., gt=0, description="Primary key ID of attachment"),
    size: str | None = Query(default=None, description="Pass 'thumb' for a cached WebP thumbnail of image attachments."),
    actor: dict | None = Depends(get_attachment_actor),
    db: Session = Depends(get_db),
):
    """Securely stream an attachment file with ownership and authorization checks."""
    row = db.execute(
        text(
            """
            SELECT attachment_id, volunteer_id, entity_type, entity_id,
                   file_kind, file_name, storage_path, mime_type, size_bytes
            FROM public.attachment
            WHERE attachment_id = :attachment_id
              AND COALESCE(is_deleted, FALSE) = FALSE
            """
        ),
        {"attachment_id": attachment_id},
    ).mappings().one_or_none()

    if not row:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attachment not found.",
        )

    authorize_attachment(db, actor, row)

    # Path traversal protection
    upload_root = settings.UPLOAD_DIR.resolve()
    target_path = (upload_root / row["storage_path"]).resolve()

    if not target_path.is_relative_to(upload_root):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access to the requested storage path is forbidden.",
        )

    if not target_path.exists() or not target_path.is_file():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attachment file could not be found on storage.",
        )

    variant = "orig"
    media_type = row["mime_type"] or "application/octet-stream"
    file_name = row["file_name"]
    if size == "thumb" and row["file_kind"] == "IMAGE":
        thumb = ensure_thumbnail(attachment_id, target_path)
        if thumb is not None:
            target_path = thumb
            variant = "thumb"
            media_type = "image/webp"
            file_name = f"{Path(row['file_name']).stem}.webp"

    stat = target_path.stat()
    etag = f'"{attachment_id}-{variant}-{stat.st_size}-{stat.st_mtime_ns}"'
    cache_headers = {
        "Cache-Control": "private, max-age=86400, immutable",
        "ETag": etag,
    }
    inm = request.headers.get("if-none-match", "")
    if inm and (inm.strip() == "*" or any(part.strip().removeprefix("W/") == etag for part in inm.split(","))):
        return Response(status_code=status.HTTP_304_NOT_MODIFIED, headers=cache_headers)

    return FileResponse(
        path=target_path,
        media_type=media_type,
        filename=file_name,
        content_disposition_type="inline",
        headers=cache_headers,
    )


@router.get(
    "/{attachment_id}/download",
    summary="Download an attachment as file attachment",
)
@router.get(
    "/api/attachments/{attachment_id}/download",
    include_in_schema=False,
)
def download_attachment(
    attachment_id: int = FastApiPath(..., gt=0),
    actor: dict | None = Depends(get_attachment_actor),
    db: Session = Depends(get_db),
):
    """Force download of an attachment with Content-Disposition: attachment."""
    row = db.execute(
        text(
            """
            SELECT attachment_id, volunteer_id, entity_type, entity_id,
                   file_kind, file_name, storage_path, mime_type, size_bytes
            FROM public.attachment
            WHERE attachment_id = :attachment_id
              AND COALESCE(is_deleted, FALSE) = FALSE
            """
        ),
        {"attachment_id": attachment_id},
    ).mappings().one_or_none()

    if not row:
        raise HTTPException(status_code=404, detail="Attachment not found.")

    authorize_attachment(db, actor, row)

    upload_root = settings.UPLOAD_DIR.resolve()
    target_path = (upload_root / row["storage_path"]).resolve()
    if not target_path.is_relative_to(upload_root) or not target_path.is_file():
        raise HTTPException(status_code=404, detail="Attachment file not found.")

    return FileResponse(
        path=target_path,
        media_type=row["mime_type"] or "application/octet-stream",
        filename=row["file_name"],
        content_disposition_type="attachment",
        headers={"Cache-Control": "private, no-store"},
    )


@router.get(
    "/{attachment_id}/meta",
    summary="Get attachment metadata",
)
@router.get(
    "/api/attachments/{attachment_id}/meta",
    include_in_schema=False,
)
def get_attachment_metadata(
    attachment_id: int = FastApiPath(..., gt=0),
    actor: dict | None = Depends(get_attachment_actor),
    db: Session = Depends(get_db),
):
    """Return attachment metadata record."""
    row = db.execute(
        text(
            """
            SELECT attachment_id, volunteer_id, entity_type, entity_id,
                   file_kind, file_name, storage_path, mime_type, size_bytes,
                   caption, created_at
            FROM public.attachment
            WHERE attachment_id = :attachment_id
              AND COALESCE(is_deleted, FALSE) = FALSE
            """
        ),
        {"attachment_id": attachment_id},
    ).mappings().one_or_none()

    if not row:
        raise HTTPException(status_code=404, detail="Attachment not found.")

    authorize_attachment(db, actor, row)

    d = dict(row)
    d["file_url"] = f"/api/attachments/{d['attachment_id']}"
    return {"success": True, "data": d}
