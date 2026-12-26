"""Shared attachment service for OneHealth.

Supports optional photos (images), videos, and documents across all modules:
1. Event Report (EVENT_REPORT)
2. Referral (REFERRAL)
3. Awareness Activity (AWARENESS_ACTIVITY)
4. Sample Support (SAMPLE_SUPPORT)
5. Capacity Building (TRAINING_IMPARTED, TRAINING_ATTENDED)
6. Success Stories (SUCCESS_STORY)

Enforces magic bytes verification, file extension whitelisting, size limits,
atomic storage paths, and N+1 prevention for batch queries.
"""

import base64
from collections import Counter
from dataclasses import dataclass
import logging
from pathlib import Path
import re
from typing import Any, TypeVar

from fastapi import HTTPException, Request, UploadFile
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, ValidationError
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config.settings import settings

logger = logging.getLogger(__name__)

MB = 1024 * 1024
T = TypeVar("T", bound=BaseModel)
SUBDIR = "events"


# ============================================================================
# Schemas & Specifications
# ============================================================================

@dataclass(frozen=True)
class KindSpec:
    file_kind: str  # Value stored in public.attachment.file_kind
    max_count: int
    max_bytes: int
    label: str
    extensions: tuple[str, ...]


SPECS: dict[str, KindSpec] = {
    "photos": KindSpec(
        file_kind="IMAGE",
        max_count=5,
        max_bytes=5 * MB,
        label="Photographs",
        extensions=(".jpg", ".jpeg", ".png", ".webp"),
    ),
    "videos": KindSpec(
        file_kind="VIDEO",
        max_count=2,
        max_bytes=25 * MB,  # Aligned with PostgreSQL ck_attachment_size constraint (25 MB)
        label="Videos",
        extensions=(".mp4", ".webm", ".mov", ".m4v", ".3gp", ".mkv", ".avi"),
    ),
    "documents": KindSpec(
        file_kind="DOCUMENT",
        max_count=4,
        max_bytes=10 * MB,
        label="Documents",
        extensions=(".pdf", ".doc", ".docx", ".xls", ".xlsx"),
    ),
}


# Top-level request fields the client may send to REMOVE existing attachments
# on an edit. Each id becomes a removal marker fed to sync_entity_attachments.
REMOVAL_FIELD_NAMES = {
    "removed_attachment_ids", "removed_attachments", "deleted_attachment_ids",
    "delete_attachment_ids", "remove_attachment_ids", "removed_ids", "deleted_ids",
}


def _extract_removal_ids(val: Any) -> list[int]:
    """Coerce a removal value (int, csv string, JSON list, or list) to ids."""
    out: list[int] = []
    if val is None:
        return out
    if isinstance(val, bool):
        return out
    if isinstance(val, (int, float)):
        return [int(val)]
    if isinstance(val, str):
        s = val.strip()
        if s.startswith("[") and s.endswith("]"):
            import json
            try:
                parsed = json.loads(s)
                if isinstance(parsed, list):
                    return [int(x) for x in parsed if str(x).strip().lstrip("-").isdigit()]
            except Exception:
                pass
        for part in s.split(","):
            p = part.strip()
            if p.lstrip("-").isdigit():
                out.append(int(p))
        return out
    if isinstance(val, (list, tuple, set)):
        for x in val:
            out.extend(_extract_removal_ids(x))
    return out


class AttachmentResponse(BaseModel):
    """Standard attachment schema returned in GET and POST responses."""
    attachment_id: int
    file_kind: str
    file_name: str
    storage_path: str | None = None
    mime_type: str | None = None
    size_bytes: int
    caption: str | None = None
    url: str | None = None
    file_url: str | None = None


@dataclass
class ReadyFile:
    file_kind: str
    file_name: str
    ext: str
    data: bytes
    mime_type: str


# ============================================================================
# Validation Utilities
# ============================================================================

def upload_limits() -> dict[str, dict[str, Any]]:
    """Return upload limits for form metadata."""
    return {
        field: {
            "max": s.max_count,
            "mb": s.max_bytes // MB,
            "label": s.label,
            "extensions": list(s.extensions),
        }
        for field, s in SPECS.items()
    }


def _invalid(detail: str) -> HTTPException:
    return HTTPException(status_code=422, detail=detail)


def _is_image(head: bytes) -> bool:
    """Validate image magic bytes (JPEG, PNG, WebP)."""
    return (
        head.startswith(b"\xff\xd8\xff")  # JPEG
        or head.startswith(b"\x89PNG\r\n\x1a\n")  # PNG
        or (head[:4] == b"RIFF" and head[8:12] == b"WEBP")  # WebP
    )


def _is_office_doc(head: bytes) -> bool:
    """Validate docx/xlsx (ZIP PK) or doc/xls (OLE CFB)."""
    if not head:
        return False
    return head.startswith(b"PK\x03\x04") or head.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1")


def _is_document(head: bytes) -> bool:
    return _is_pdf(head) or _is_office_doc(head)


def _is_video(head: bytes) -> bool:
    if not head:
        return False
    return (
        b"ftyp" in head[:16]
        or head.startswith(b"\x1aE\xdf\xa3")
        or head.startswith(b"\x00\x00\x00")
    )


def _is_pdf(head: bytes) -> bool:
    """Validate PDF magic bytes (per ISO 32000-1, %PDF within first 1024 bytes or after BOM/spaces)."""
    if not head:
        return False
    trimmed = head.lstrip(b"\xef\xbb\xbf \t\r\n")
    return trimmed.startswith(b"%PDF") or b"%PDF" in head[:1024]


def sanitize_filename(filename: str) -> str:
    """Sanitize user-provided filename to prevent path traversal."""
    name = Path(filename).name.strip()
    name = re.sub(r"[^\w\.\-\s]", "_", name)
    return name[:255] or "attachment"


def _extract_file_data(item: Any, spec: KindSpec) -> tuple[str, bytes, str]:
    """Extract (file_name, data, mime_type) from UploadFile, dict, or base64 str.
    
    Guarantees that empty, dummy, or non-matching payloads are ignored and never
    auto-uploaded as documents or files.
    """
    if hasattr(item, "filename") and hasattr(item, "file"):
        if not item.filename or not str(item.filename).strip():
            return "", b"", ""
        clean_name = sanitize_filename(item.filename)
        try:
            item.file.seek(0)
        except Exception:
            pass
        data = item.file.read(spec.max_bytes + 1)
        if not data:
            return "", b"", ""
        mime = (getattr(item, "content_type", "") or "")[:100]
        return clean_name, data, mime

    # Handle stringified JSON from mobile multipart requests e.g. '{"file_name": "...", "base64": "..."}'
    if isinstance(item, str) and item.strip():
        s = item.strip()
        if (s.startswith("{") and s.endswith("}")) or (s.startswith("[") and s.endswith("]")):
            import json
            try:
                parsed = json.loads(s)
                if isinstance(parsed, dict):
                    return _extract_file_data(parsed, spec)
            except Exception:
                pass

    if isinstance(item, dict):
        has_new_payload = any(
            bool(item.get(k))
            for k in ("base64", "data", "content", "base64Data", "base64String", "bytes", "file")
        )
        if not has_new_payload:
            return "", b"", ""

        raw_b64 = (
            item.get("base64")
            or item.get("data")
            or item.get("content")
            or item.get("base64Data")
            or item.get("base64String")
            or item.get("bytes")
            or item.get("file")
            or ""
        )
        if not isinstance(raw_b64, str) or not raw_b64.strip():
            return "", b"", ""

        s_b64 = raw_b64.strip()
        if s_b64.lower() in ("test", "dummy", "null", "undefined", "none", "false", "true", "n/a", "na", "no", "[]", "{}"):
            return "", b"", ""

        file_name = sanitize_filename(
            item.get("file_name")
            or item.get("filename")
            or item.get("name")
            or item.get("fileName")
            or f"{spec.file_kind.lower()}{spec.extensions[0]}"
        )
        mime = (
            item.get("mime_type")
            or item.get("mimeType")
            or item.get("type")
            or item.get("contentType")
            or ""
        )[:100]
        if "," in raw_b64 and "base64" in raw_b64:
            header, raw_b64 = raw_b64.split(",", 1)
            if not mime and ":" in header and ";" in header:
                mime = header.split(":", 1)[1].split(";", 1)[0]
        try:
            data = base64.b64decode(raw_b64)
        except Exception:
            return "", b"", ""

        if not data:
            return "", b"", ""

        # Validate magic bytes for document
        if spec.file_kind == "DOCUMENT" and not _is_document(data[:1024]):
            return "", b"", ""

        return file_name, data, mime

    if isinstance(item, (int, float)):
        return "", b"", ""

    if isinstance(item, str) and item.strip():
        s = item.strip()
        # 1. Ignore digit IDs (retained attachment ID reference)
        if s.isdigit():
            return "", b"", ""
        # 2. Ignore existing paths, URLs, or filename strings (e.g. "document.pdf", "image.jpg")
        if (
            s.startswith(("/uploads/", "uploads/", "http://", "https://", "/api/attachments/"))
            or "/" in s
            or "\\" in s
            or any(s.lower().endswith(ext) for ext in (".pdf", ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".doc", ".docx", ".xls", ".xlsx"))
        ):
            return "", b"", ""
        # 3. Ignore dummy/placeholder strings
        if s.lower() in ("test", "dummy", "null", "none", "undefined", "false", "true", "[]", "{}", "n/a", "na", "no"):
            return "", b"", ""

        is_data_uri = s.startswith("data:") and ";base64," in s
        if not is_data_uri and len(s) < 64:
            return "", b"", ""

        raw_b64 = s
        mime = ""
        if is_data_uri:
            header, raw_b64 = raw_b64.split(",", 1)
            if ":" in header and ";" in header:
                mime = header.split(":", 1)[1].split(";", 1)[0].strip()

        try:
            data = base64.b64decode(raw_b64)
        except Exception:
            return "", b"", ""

        if not data:
            return "", b"", ""

        if spec.file_kind == "DOCUMENT":
            if _is_pdf(data[:1024]):
                ext = ".pdf"
                mime = mime or "application/pdf"
            elif _is_office_doc(data[:1024]):
                ext = ".docx"
                mime = mime or "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            else:
                # Do NOT auto-upload arbitrary string bytes as a document!
                return "", b"", ""
        elif spec.file_kind == "IMAGE":
            if data.startswith(b"\x89PNG"):
                ext = ".png"
                mime = mime or "image/png"
            elif data.startswith(b"\xff\xd8\xff"):
                ext = ".jpg"
                mime = mime or "image/jpeg"
            elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
                ext = ".webp"
                mime = mime or "image/webp"
            else:
                return "", b"", ""
        elif spec.file_kind == "VIDEO":
            if _is_video(data[:16]):
                ext = ".mp4"
                mime = mime or "video/mp4"
            else:
                return "", b"", ""
        else:
            return "", b"", ""

        file_name = f"{spec.file_kind.lower()}{ext}"
        return file_name, data, mime

    return "", b"", ""


def read_all(files_by_field: dict[str, list[Any]]) -> list[ReadyFile]:
    """Validate every uploaded file against its kind's limits and magic bytes.

    Accepts UploadFile instances, dictionaries with base64 data, or raw base64 strings.
    Raises 422 immediately on any invalid file before writing to disk.
    """
    ready: list[ReadyFile] = []

    for field, spec in SPECS.items():
        raw_items = files_by_field.get(field, [])
        if not isinstance(raw_items, list):
            raw_items = [raw_items] if raw_items else []

        flattened: list[Any] = []
        for x in raw_items:
            if isinstance(x, str):
                s = x.strip()
                if (s.startswith("[") and s.endswith("]")) or (s.startswith("{") and s.endswith("}")):
                    import json
                    try:
                        parsed = json.loads(s)
                        if isinstance(parsed, list):
                            flattened.extend(parsed)
                        elif isinstance(parsed, dict):
                            flattened.append(parsed)
                        else:
                            flattened.append(x)
                    except Exception:
                        flattened.append(x)
                else:
                    flattened.append(x)
            elif isinstance(x, list):
                flattened.extend(x)
            elif x:
                flattened.append(x)

        valid_items = [f for f in flattened if f]
        if len(valid_items) > spec.max_count:
            raise _invalid(f"{spec.label}: at most {spec.max_count} may be attached.")

        for item in valid_items:
            clean_name, data, mime_type = _extract_file_data(item, spec)
            if not clean_name and not data:
                continue

            ext = Path(clean_name).suffix.lower()
            if not ext and mime_type:
                if "jpeg" in mime_type or "jpg" in mime_type:
                    ext = ".jpg"
                elif "png" in mime_type:
                    ext = ".png"
                elif "webp" in mime_type:
                    ext = ".webp"
                elif "pdf" in mime_type:
                    ext = ".pdf"
                elif "mp4" in mime_type:
                    ext = ".mp4"
                elif "webm" in mime_type:
                    ext = ".webm"
                if ext:
                    clean_name = f"{clean_name}{ext}"
            elif not ext and spec.extensions:
                ext = spec.extensions[0]
                clean_name = f"{clean_name}{ext}"

            if ext not in spec.extensions:
                raise _invalid(
                    f'"{clean_name}" is not an accepted {spec.label.lower()[:-1]} '
                    f"format ({', '.join(spec.extensions)})."
                )

            # Read bounded bytes
            if not data:
                raise _invalid(f'"{clean_name}" is empty.')
            if len(data) > spec.max_bytes:
                raise _invalid(
                    f'"{clean_name}" exceeds the {spec.max_bytes // MB} MB limit '
                    f"for {spec.label.lower()}."
                )

            # Strict magic bytes content check
            print(f"[DEBUG ATTACHMENT] clean_name={clean_name!r}, ext={ext!r}, len={len(data)}, head={data[:40]!r}", flush=True)
            if spec.file_kind == "IMAGE" and not _is_image(data[:12]):
                # If image extension says .jpg but content is PNG (or vice versa), auto-correct extension
                if data.startswith(b"\x89PNG\r\n\x1a\n"):
                    ext = ".png"
                    clean_name = f"{Path(clean_name).stem}.png"
                elif data.startswith(b"\xff\xd8\xff"):
                    ext = ".jpg"
                    clean_name = f"{Path(clean_name).stem}.jpg"
                elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
                    ext = ".webp"
                    clean_name = f"{Path(clean_name).stem}.webp"
                else:
                    raise _invalid(f'"{clean_name}" is not a valid image file.')

            if ext == ".pdf":
                if not _is_pdf(data[:1024]):
                    raise _invalid(f'"{clean_name}" is not a valid PDF document.')

            # Inferred / provided MIME type
            if not mime_type or mime_type == "application/octet-stream":
                if ext in (".jpg", ".jpeg"):
                    mime_type = "image/jpeg"
                elif ext == ".png":
                    mime_type = "image/png"
                elif ext == ".webp":
                    mime_type = "image/webp"
                elif ext == ".mp4":
                    mime_type = "video/mp4"
                elif ext == ".webm":
                    mime_type = "video/webm"
                elif ext == ".pdf":
                    mime_type = "application/pdf"

            ready.append(
                ReadyFile(
                    file_kind=spec.file_kind,
                    file_name=clean_name,
                    ext=ext,
                    data=data,
                    mime_type=mime_type,
                )
            )

    return ready


# ============================================================================
# Storage Operations
# ============================================================================

def save_files(
    entity_subdir: str,
    entity_code: str,
    files: list[ReadyFile],
) -> list[dict[str, Any]]:
    """Write validated files under settings.UPLOAD_DIR/<subdir>/<code-slug>/."""
    safe_subdir = sanitize_filename(entity_subdir).replace(".", "_")
    safe_code = sanitize_filename(entity_code).replace(".", "_")
    folder = Path(safe_subdir) / safe_code

    rows: list[dict[str, Any]] = []
    for index, f in enumerate(files, start=1):
        filename = f"{f.file_kind.lower()}_{index}{f.ext}"
        relative = folder / filename
        target = settings.UPLOAD_DIR / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(f.data)

        rows.append(
            {
                "file_kind": f.file_kind,
                "file_name": f.file_name,
                "storage_path": relative.as_posix(),
                "mime_type": f.mime_type or None,
                "size_bytes": len(f.data),
            }
        )

    return rows


def delete_files(entity_subdir: str, entity_code: str) -> None:
    """Remove an entity's attachment folder — used to rollback orphaned files."""
    safe_subdir = sanitize_filename(entity_subdir).replace(".", "_")
    safe_code = sanitize_filename(entity_code).replace(".", "_")
    folder = settings.UPLOAD_DIR / safe_subdir / safe_code
    if folder.exists() and folder.is_dir():
        try:
            for child in folder.iterdir():
                if child.is_file():
                    child.unlink(missing_ok=True)
            folder.rmdir()
        except Exception as exc:
            logger.warning("Could not clean up attachment folder %s: %s", folder, exc)


def save_all(event_code: str, files: list[ReadyFile]) -> list[dict[str, Any]]:
    """Events compatibility wrapper for save_files."""
    return save_files(SUBDIR, event_code, files)


def delete_saved(event_code: str) -> None:
    """Events compatibility wrapper for delete_files."""
    delete_files(SUBDIR, event_code)


# ============================================================================
# Database Operations
# ============================================================================

def insert_attachments(
    db: Session,
    volunteer_id: int,
    entity_type: str,
    entity_id: int,
    file_rows: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Persist attachment metadata in public.attachment and return created items."""
    if not file_rows:
        return []

    query = text(
        """
        INSERT INTO public.attachment (
            volunteer_id,
            entity_type,
            entity_id,
            file_kind,
            file_name,
            storage_path,
            mime_type,
            size_bytes
        ) VALUES (
            :volunteer_id,
            :entity_type,
            :entity_id,
            :file_kind,
            :file_name,
            :storage_path,
            :mime_type,
            :size_bytes
        )
        RETURNING attachment_id, file_kind, file_name, storage_path, mime_type, size_bytes, caption
        """
    )

    created: list[dict[str, Any]] = []
    for row in file_rows:
        res = db.execute(
            query,
            {
                "volunteer_id": volunteer_id,
                "entity_type": entity_type,
                "entity_id": entity_id,
                "file_kind": row["file_kind"],
                "file_name": row["file_name"],
                "storage_path": row["storage_path"],
                "mime_type": row.get("mime_type"),
                "size_bytes": row["size_bytes"],
            },
        ).mappings().one()

        item = dict(res)
        sp = item.get("storage_path") or ""
        item["file_url"] = f"/api/attachments/{item['attachment_id']}"
        item["url"] = f"/uploads/{sp}" if sp else item["file_url"]
        if item.get("file_kind") == "IMAGE" and sp:
            try:
                from app.common.thumbnails import ensure_thumbnail
                ensure_thumbnail(item["attachment_id"], settings.UPLOAD_DIR.resolve() / sp)
            except Exception as exc:
                logger.warning("Pre-generating thumbnail failed for %s: %s", item["attachment_id"], exc)
        created.append(item)

    return created


def sync_entity_attachments(
    db: Session,
    volunteer_id: int,
    entity_type: str,
    entity_id: int,
    entity_subdir: str,
    entity_code: str,
    files_by_field: dict[str, list[Any]],
) -> list[dict[str, Any]]:
    """Synchronize attachments on update/edit — NON-DESTRUCTIVE.

    An edit NEVER deletes an attachment just because the client omitted it.
    1. New files are added. A re-sent copy of a still-present file (same kind +
       name + size) is detected and NOT duplicated.
    2. An attachment is removed ONLY when the client explicitly asks: an item
       ``{"attachment_id": N, "remove": true}`` inside photos/videos/documents,
       or a top-level ``removed_attachment_ids`` list. Removal is a soft delete
       (is_deleted = TRUE); the file on disk is left in place.
    3. Everything else the client sends (references to kept files) is ignored
       for deletion, so untouched attachments always survive.
    4. Returns the active attachment list for the entity.
    """
    # NON-DESTRUCTIVE edit: an edit never auto-deletes an attachment just
    # because the client did not re-send it. Existing attachments are preserved
    # unless the client EXPLICITLY marks one for removal — either an item with a
    # truthy remove/delete flag inside photos/videos/documents, or a top-level
    # removed_attachment_ids list (the parser turns that into such markers).
    # New files are added; a re-sent copy of a still-present file (same kind +
    # name + size) is NOT duplicated.
    current_atts = get_attachments_for_entity(db, entity_type, entity_id)

    def _truthy(v: Any) -> bool:
        if isinstance(v, bool):
            return v
        if isinstance(v, (int, float)):
            return v != 0
        if isinstance(v, str):
            return v.strip().lower() in ("1", "true", "yes", "y", "remove", "delete", "deleted")
        return False

    def _resolve_id(att_id=None, url=None, sp=None, fn=None):
        if att_id is not None:
            try:
                return int(att_id)
            except (ValueError, TypeError):
                pass
        if url:
            m = re.search(r"/attachments/(\d+)", str(url))
            if m:
                return int(m.group(1))
        if sp:
            spv = str(sp).strip()
            for a in current_atts:
                if (a.get("storage_path") or "") == spv:
                    return a.get("attachment_id")
        if fn:
            fnv = str(fn).strip()
            for a in current_atts:
                if (a.get("file_name") or "") == fnv:
                    return a.get("attachment_id")
        return None

    # 1. Collect explicit removal requests from any submitted item.
    _removal_keys = ("remove", "delete", "deleted", "is_deleted", "_delete", "_destroy", "removed")
    removed_ids: set[int] = set()
    for raw_items in files_by_field.values():
        items_list = raw_items if isinstance(raw_items, list) else ([raw_items] if raw_items else [])
        for it in items_list:
            if isinstance(it, dict) and any(_truthy(it.get(k)) for k in _removal_keys):
                rid = _resolve_id(
                    att_id=it.get("attachment_id") or it.get("id"),
                    url=it.get("url") or it.get("file_url") or it.get("storage_path") or "",
                    sp=it.get("storage_path"),
                    fn=it.get("file_name") or it.get("name"),
                )
                if rid is not None:
                    removed_ids.add(rid)

    valid_removed = {a["attachment_id"] for a in current_atts} & removed_ids
    for rid in valid_removed:
        db.execute(
            text("""
                UPDATE public.attachment
                SET is_deleted = TRUE, deleted_at = CURRENT_TIMESTAMP
                WHERE attachment_id = :id
            """),
            {"id": rid},
        )
        logger.info("Removed attachment %d for %s entity_id=%d (explicit)", rid, entity_type, entity_id)

    # 2. Add genuinely new files; a re-sent copy of a still-present file is skipped.
    remaining = [a for a in current_atts if a["attachment_id"] not in valid_removed]
    existing_by_key: dict[tuple[Any, Any, Any], list[int]] = {}
    for a in remaining:
        existing_by_key.setdefault(
            (a.get("file_kind"), a.get("file_name"), a.get("size_bytes")), []
        ).append(a.get("attachment_id"))

    ready_files = read_all(files_by_field)
    new_files: list[ReadyFile] = []
    for rf in ready_files:
        key = (rf.file_kind, rf.file_name, len(rf.data))
        ids = existing_by_key.get(key)
        if ids:
            ids.pop(0)
            if not ids:
                existing_by_key.pop(key, None)
        else:
            new_files.append(rf)

    if new_files:
        rows = save_files(entity_subdir, entity_code, new_files)
        insert_attachments(db, volunteer_id, entity_type, entity_id, rows)

    return get_attachments_for_entity(db, entity_type, entity_id)


def get_attachments_for_entity(
    db: Session,
    entity_type: str,
    entity_id: int,
) -> list[dict[str, Any]]:
    """Retrieve all attachments for a single record."""
    query = text(
        """
        SELECT attachment_id, file_kind, file_name, storage_path,
               mime_type, size_bytes, caption
        FROM public.attachment
        WHERE entity_type = :entity_type
          AND entity_id = :entity_id
          AND COALESCE(is_deleted, FALSE) = FALSE
        ORDER BY attachment_id ASC
        """
    )
    rows = db.execute(
        query, {"entity_type": entity_type, "entity_id": entity_id}
    ).mappings().all()

    items = []
    for r in rows:
        d = dict(r)
        sp = d.get("storage_path") or ""
        d["file_url"] = f"/api/attachments/{d['attachment_id']}"
        d["url"] = f"/uploads/{sp}" if sp else d["file_url"]
        items.append(d)
    return items


def split_attachments(att_list: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """Split a list of attachments into photos, videos, documents, and total attachments."""
    return {
        "attachments": att_list,
        "photos": [a for a in att_list if a.get("file_kind") == "IMAGE"],
        "videos": [a for a in att_list if a.get("file_kind") == "VIDEO"],
        "documents": [a for a in att_list if a.get("file_kind") == "DOCUMENT"],
    }


def attach_to_items(
    db: Session,
    entity_type: str,
    items: list[dict[str, Any]],
    id_key: str,
) -> None:
    """Batch-fetch and attach attachments to a list of records in a single query.
    Directly populates 'attachments', 'photos', 'videos', and 'documents' on each item.
    """
    if not items:
        return

    entity_ids = [item[id_key] for item in items if item.get(id_key) is not None]
    if not entity_ids:
        for item in items:
            item["attachments"] = []
            item["photos"] = []
            item["videos"] = []
            item["documents"] = []
        return

    query = text(
        """
        SELECT attachment_id, entity_id, file_kind, file_name, storage_path,
               mime_type, size_bytes, caption
        FROM public.attachment
        WHERE entity_type = :entity_type
          AND entity_id = ANY(:entity_ids)
          AND COALESCE(is_deleted, FALSE) = FALSE
        ORDER BY attachment_id ASC
        """
    )
    rows = db.execute(
        query, {"entity_type": entity_type, "entity_ids": entity_ids}
    ).mappings().all()

    grouped: dict[int, list[dict[str, Any]]] = {}
    for r in rows:
        d = dict(r)
        ent_id = d.pop("entity_id")
        sp = d.get("storage_path") or ""
        d["file_url"] = f"/api/attachments/{d['attachment_id']}"
        d["url"] = f"/uploads/{sp}" if sp else d["file_url"]
        grouped.setdefault(ent_id, []).append(d)

    for item in items:
        record_id = item.get(id_key)
        att_list = grouped.get(record_id, [])
        item["attachments"] = att_list
        item["photos"] = [a for a in att_list if a.get("file_kind") == "IMAGE"]
        item["videos"] = [a for a in att_list if a.get("file_kind") == "VIDEO"]
        item["documents"] = [a for a in att_list if a.get("file_kind") == "DOCUMENT"]


# ============================================================================
# Dual Parser for JSON and Multipart/Form-data
# ============================================================================

def _classify_media_item(item: Any, key_name: str = "") -> str:
    """Classify an unknown media item/upload into 'photos', 'videos', or 'documents'."""
    k = key_name.lower().strip()
    if any(s in k for s in ("video", "vid", "mp4")):
        return "videos"
    if any(s in k for s in ("photo", "image", "pic", "img")):
        return "photos"
    if any(s in k for s in ("doc", "pdf", "manifest", "report", "sheet", "record", "prescription")):
        return "documents"

    # Inspect item properties
    name = ""
    mime = ""
    if hasattr(item, "filename"):
        name = getattr(item, "filename", "") or ""
        mime = (getattr(item, "content_type", "") or "").lower()
    elif isinstance(item, dict):
        name = (
            item.get("file_name")
            or item.get("filename")
            or item.get("name")
            or item.get("fileName")
            or ""
        )
        mime = (
            item.get("mime_type")
            or item.get("mimeType")
            or item.get("type")
            or item.get("contentType")
            or ""
        ).lower()
        raw = str(
            item.get("base64")
            or item.get("data")
            or item.get("content")
            or item.get("base64Data")
            or item.get("base64String")
            or ""
        )
        if not mime and raw.startswith("data:"):
            mime = raw.split(":", 1)[1].split(";", 1)[0].lower()
    elif isinstance(item, str):
        s = item.strip()
        if s.startswith("data:"):
            mime = s.split(":", 1)[1].split(";", 1)[0].lower()
        elif len(s) > 30 and not s.startswith("{") and not s.startswith("["):
            try:
                head = base64.b64decode(s[:64])
                if _is_image(head[:12]):
                    return "photos"
                if _is_pdf(head[:8]):
                    return "documents"
                if b"ftyp" in head[:16] or b"webm" in head[:16] or b"\x1a\x45\xdf\xa3" in head[:8]:
                    return "videos"
            except Exception:
                pass

    ext = Path(name).suffix.lower()
    if mime.startswith("video/") or ext in SPECS["videos"].extensions:
        return "videos"
    if mime.startswith("image/") or ext in SPECS["photos"].extensions:
        return "photos"
    if mime.startswith("application/") or mime.startswith("text/") or ext in SPECS["documents"].extensions:
        return "documents"

    return "documents"


def _clean_fields_for_validation(raw_fields: dict[str, Any]) -> dict[str, Any]:
    cleaned: dict[str, Any] = {}
    for k, v in raw_fields.items():
        if v in ("", "null", "undefined", "None", None):
            cleaned[k] = None
        else:
            cleaned[k] = v

    # Treat 0 or "0" for optional foreign keys/IDs as None
    for fk in (
        "department_id", "awareness_topic_id", "awareness_activity_id",
        "sample_type_id", "village_lgd_code", "state_lgd_code",
        "district_lgd_code", "block_lgd_code", "gram_panchayat_lgd_code",
        "training_id", "institution_type_id", "education_id", "profession_id",
        "supervisor_id"
    ):
        if cleaned.get(fk) in (0, "0"):
            cleaned[fk] = None

    return cleaned


async def parse_multipart_or_json(request: Request, schema_cls: type[T]) -> T:
    """Parse request as either multipart/form-data (with optional file uploads)
    or application/json (for backward compatibility).
    Supports flexible field names: photos/photo/images, videos/video, documents/document/docs, files.
    """
    content_type = request.headers.get("content-type", "").lower()
    fields: dict[str, Any] = {}
    photos: list[Any] = []
    videos: list[Any] = []
    documents: list[Any] = []
    parsed_successfully = False

    def process_form_items(items):
        for key, value in items:
            k = key.lower().strip()
            norm_k = re.sub(r"(\[\d*\]|\.\d+|\_\d+)$", "", k)

            if norm_k in REMOVAL_FIELD_NAMES:
                for rid in _extract_removal_ids(value):
                    documents.append({"attachment_id": rid, "remove": True})
                continue

            items_to_process: list[Any] = []
            if isinstance(value, str):
                s = value.strip()
                if (s.startswith("[") and s.endswith("]")) or (s.startswith("{") and s.endswith("}")):
                    import json
                    try:
                        parsed = json.loads(s)
                        if isinstance(parsed, list):
                            items_to_process.extend(parsed)
                        elif isinstance(parsed, dict):
                            items_to_process.append(parsed)
                        else:
                            items_to_process.append(value)
                    except Exception:
                        items_to_process.append(value)
                else:
                    items_to_process.append(value)
            else:
                items_to_process.append(value)

            is_media_key = (
                any(
                    p in norm_k
                    for p in (
                        "photo", "image", "pic", "img",
                        "video", "vid",
                        "doc", "pdf", "manifest", "sheet", "prescription",
                        "file", "attachment", "media", "upload",
                    )
                )
                and "topic" not in norm_k
            )
            has_upload_obj = any(hasattr(v, "filename") and bool(v.filename) for v in items_to_process)
            has_b64_dict = any(
                isinstance(v, dict) and bool(
                    v.get("base64")
                    or v.get("data")
                    or v.get("content")
                    or v.get("base64Data")
                    or v.get("base64String")
                    or v.get("bytes")
                )
                for v in items_to_process
            )

            if is_media_key or has_upload_obj or has_b64_dict:
                for item in items_to_process:
                    if not item:
                        continue
                    target_kind = _classify_media_item(item, key_name=norm_k)
                    if target_kind == "videos":
                        videos.append(item)
                    elif target_kind == "photos":
                        photos.append(item)
                    else:
                        documents.append(item)
            else:
                if isinstance(value, str) and value.strip() in ("", "null", "undefined", "None"):
                    clean_val = None
                else:
                    clean_val = value

                def _add_field_val(target_key: str, val: Any) -> None:
                    if target_key in fields:
                        existing = fields[target_key]
                        if isinstance(existing, list):
                            if val is not None:
                                existing.append(val)
                        elif existing is not None:
                            if val is not None:
                                fields[target_key] = [existing, val]
                        else:
                            fields[target_key] = val
                    else:
                        fields[target_key] = val

                _add_field_val(key, clean_val)
                if norm_k != key:
                    _add_field_val(norm_k, clean_val)

    # 1. Try reading as form data if multipart or urlencoded
    if "multipart" in content_type or "form-urlencoded" in content_type:
        try:
            form = await request.form()
            process_form_items(form.multi_items())
            parsed_successfully = True
        except Exception as e:
            logger.warning("Could not parse form directly (%s), falling back to json/body", e)

    # 2. Try JSON if not parsed as form yet
    if not parsed_successfully:
        try:
            body = await request.json()
            if isinstance(body, dict):
                schema_non_media_fields = {
                    "volunteer_id", "client_ref", "device_id", "sample_type_id", "sample_date",
                    "sample_count", "village_lgd_code", "latitude", "longitude", "gps_accuracy_m",
                    "gps_unavailable_reason", "captured_at", "search", "page", "page_size",
                    "verification_status", "status", "activity_date", "description", "target_audience",
                    "male_participants", "female_participants", "transgender_participants",
                    "department_id", "department_ids", "departments", "event_id", "referral_id", "awareness_id", "sample_id",
                    "awareness_topic_id", "awareness_topic_ids", "topic_id", "topic_ids", "topics",
                    "topic_other", "department_other", "awareness_activity_id",
                    "remarks", "remark", "notes", "activity_description", "desc", "details", "comments",
                    "topic_name", "department_name",
                }

                for key in list(body.keys()):
                    val = body[key]
                    if val is None or val == "":
                        fields[key] = None
                        continue

                    k = key.lower().strip()
                    norm_k = re.sub(r"(\[\d*\]|\.\d+|\_\d+)$", "", k)

                    if norm_k in REMOVAL_FIELD_NAMES:
                        body.pop(key, None)
                        for rid in _extract_removal_ids(val):
                            documents.append({"attachment_id": rid, "remove": True})
                        continue

                    is_media_key = (
                        any(
                            p in norm_k
                            for p in (
                                "photo", "image", "pic", "img",
                                "video", "vid",
                                "doc", "pdf", "manifest", "sheet", "prescription",
                                "file", "attachment", "media", "upload",
                            )
                        )
                        and "topic" not in norm_k
                    )

                    if is_media_key and norm_k not in schema_non_media_fields:
                        body.pop(key)
                        items: list[Any] = []
                        if isinstance(val, str):
                            s = val.strip()
                            if (s.startswith("[") and s.endswith("]")) or (s.startswith("{") and s.endswith("}")):
                                import json
                                try:
                                    parsed = json.loads(s)
                                    if isinstance(parsed, list):
                                        items.extend(parsed)
                                    elif isinstance(parsed, dict):
                                        items.append(parsed)
                                    else:
                                        items.append(val)
                                except Exception:
                                    items.append(val)
                            else:
                                items.append(val)
                        elif isinstance(val, list):
                            items.extend(val)
                        else:
                            items.append(val)

                        for item in items:
                            if not item:
                                continue
                            target = _classify_media_item(item, key_name=norm_k)
                            if target == "videos":
                                videos.append(item)
                            elif target == "photos":
                                photos.append(item)
                            else:
                                documents.append(item)
                    else:
                        fields[key] = val

                parsed_successfully = True
            elif not body:
                fields = {}
                parsed_successfully = True
        except Exception:
            pass

    # 3. Fallback: try form parser again if JSON failed
    if not parsed_successfully:
        try:
            form = await request.form()
            process_form_items(form.multi_items())
            parsed_successfully = True
        except Exception:
            pass

    # 4. Fallback: query params or empty dict if nothing in body
    if not parsed_successfully:
        try:
            raw_body = await request.body()
            if not raw_body:
                fields = dict(request.query_params)
                parsed_successfully = True
        except Exception:
            fields = {}

    cleaned_fields = _clean_fields_for_validation(fields)
    cleaned_fields["photos"] = photos
    cleaned_fields["videos"] = videos
    cleaned_fields["documents"] = documents

    try:
        return schema_cls.model_validate(cleaned_fields)
    except ValidationError as exc:
        raise RequestValidationError(errors=exc.errors()) from exc
    except Exception as exc:
        logger.exception("Error validating payload for %s: %s", schema_cls.__name__, exc)
        raise RequestValidationError(errors=[{"loc": ["body"], "msg": str(exc), "type": "value_error"}]) from exc
