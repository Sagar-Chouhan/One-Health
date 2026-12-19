"""Event attachments and unified attachment service for OneHealth.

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
from dataclasses import dataclass
import logging
from pathlib import Path
import re
import uuid
from typing import Any, TypeVar

from fastapi import HTTPException, Request, UploadFile
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, ValidationError
from sqlalchemy import bindparam, text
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
        if isinstance(raw_b64, (bytes, bytearray)):
            data = bytes(raw_b64)
            file_name = sanitize_filename(
                item.get("file_name") or item.get("filename") or item.get("name")
                or f"{spec.file_kind.lower()}{spec.extensions[0]}"
            )
            mime = str(item.get("mime_type") or item.get("mimeType") or item.get("type") or "")[:100]
            return file_name, data, mime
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


def _field_for_file_kind(file_kind: str) -> str:
    kind = (file_kind or "").upper().strip()
    mapping = {
        "IMAGE": "photos", "PHOTO": "photos", "PHOTOS": "photos",
        "VIDEO": "videos", "VIDEOS": "videos",
        "DOCUMENT": "documents", "DOC": "documents", "DOCUMENTS": "documents",
    }
    field = mapping.get(kind)
    if not field:
        raise _invalid(f"Unsupported attachment file_kind: {file_kind!r}.")
    return field


def read_all(files_by_field: dict[str, Any] | None) -> list[ReadyFile]:
    """Validate legacy media fields or a unified `attachments` array.

    Unified entries must identify their kind with file_kind (IMAGE/VIDEO/DOCUMENT),
    mime type, or a recognizable filename extension. Existing attachment references
    (attachment_id/id/url/storage_path) are ignored here; synchronization handles them.
    """
    incoming = dict(files_by_field or {})
    normalized: dict[str, list[Any]] = {name: [] for name in SPECS}

    for legacy_field in SPECS:
        raw = incoming.get(legacy_field)
        if raw is None:
            continue
        normalized[legacy_field].extend(raw if isinstance(raw, list) else [raw])

    unified = incoming.get("attachments")
    if unified is not None:
        unified_items = unified if isinstance(unified, list) else [unified]
        for item in unified_items:
            if item is None or item == "":
                continue
            if isinstance(item, dict) and (
                item.get("attachment_id") or item.get("id")
            ) and not any(item.get(k) for k in (
                "base64", "data", "content", "base64Data", "base64String", "bytes", "file"
            )):
                continue
            field = _classify_media_item(item, key_name="attachments")
            normalized[field].append(item)

    ready: list[ReadyFile] = []
    for field, spec in SPECS.items():
        flattened: list[Any] = []
        for item in normalized[field]:
            if isinstance(item, str):
                value = item.strip()
                if value.startswith(("[", "{")):
                    import json
                    try:
                        parsed = json.loads(value)
                        flattened.extend(parsed if isinstance(parsed, list) else [parsed])
                    except (ValueError, TypeError):
                        flattened.append(item)
                else:
                    flattened.append(item)
            elif isinstance(item, list):
                flattened.extend(item)
            else:
                flattened.append(item)

        flattened = [item for item in flattened if item is not None and item != ""]
        if len(flattened) > spec.max_count:
            raise _invalid(f"{spec.label}: at most {spec.max_count} may be attached.")

        for item in flattened:
            clean_name, data, mime_type = _extract_file_data(item, spec)
            if not clean_name and not data:
                # Existing IDs, URLs, and metadata-only references are not uploads.
                continue

            ext = Path(clean_name).suffix.lower()
            if not ext:
                mime = (mime_type or "").lower()
                mime_ext = {
                    "image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp",
                    "video/mp4": ".mp4", "video/webm": ".webm",
                    "application/pdf": ".pdf",
                }
                ext = mime_ext.get(mime, spec.extensions[0])
                clean_name = f"{clean_name}{ext}"

            if ext not in spec.extensions:
                raise _invalid(
                    f'"{clean_name}" is not an accepted {spec.label.lower()[:-1]} '
                    f"format ({', '.join(spec.extensions)})."
                )
            if not data:
                raise _invalid(f'"{clean_name}" is empty.')
            if len(data) > spec.max_bytes:
                raise _invalid(
                    f'"{clean_name}" exceeds the {spec.max_bytes // MB} MB limit '
                    f"for {spec.label.lower()}."
                )

            head = data[:1024]
            if spec.file_kind == "IMAGE" and not _is_image(head[:12]):
                raise _invalid(f'"{clean_name}" is not a valid image file.')
            if spec.file_kind == "DOCUMENT" and not _is_document(head):
                raise _invalid(f'"{clean_name}" is not a valid document.')
            if spec.file_kind == "VIDEO" and not _is_video(head[:16]):
                raise _invalid(f'"{clean_name}" is not a valid video file.')
            if ext == ".pdf" and not _is_pdf(head):
                raise _invalid(f'"{clean_name}" is not a valid PDF document.')

            if not mime_type or mime_type == "application/octet-stream":
                mime_type = {
                    ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
                    ".webp": "image/webp", ".mp4": "video/mp4", ".webm": "video/webm",
                    ".pdf": "application/pdf",
                }.get(ext, mime_type or "application/octet-stream")

            ready.append(ReadyFile(
                file_kind=spec.file_kind,
                file_name=clean_name,
                ext=ext,
                data=data,
                mime_type=mime_type,
            ))

    return ready


# ============================================================================
# Storage Operations
# ============================================================================

def save_files(
    entity_subdir: str,
    entity_code: str,
    files: list[ReadyFile],
) -> list[dict[str, Any]]:
    """Save files with collision-resistant names and return DB metadata rows."""
    safe_subdir = sanitize_filename(entity_subdir).replace(".", "_")
    safe_code = sanitize_filename(entity_code).replace(".", "_")
    folder = Path(safe_subdir) / safe_code
    rows: list[dict[str, Any]] = []
    written: list[Path] = []

    try:
        for file in files:
            filename = f"{file.file_kind.lower()}_{uuid.uuid4().hex}{file.ext}"
            relative = folder / filename
            target = Path(settings.UPLOAD_DIR) / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(file.data)
            written.append(target)
            rows.append({
                "file_kind": file.file_kind,
                "file_name": file.file_name,
                "storage_path": relative.as_posix(),
                "mime_type": file.mime_type or None,
                "size_bytes": len(file.data),
            })
        return rows
    except Exception:
        for target in written:
            try:
                target.unlink(missing_ok=True)
            except OSError:
                logger.exception("Could not clean up partially saved attachment: %s", target)
        raise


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
        created.append(item)

    return created


def sync_entity_attachments(
    db: Session,
    volunteer_id: int,
    entity_type: str,
    entity_id: int,
    entity_subdir: str,
    entity_code: str,
    files_by_field: dict[str, Any],
) -> list[dict[str, Any]]:
    """Synchronize attachments using hard deletes.

    Supports the unified `attachments` array and legacy photos/videos/documents.
    For a submitted unified array, it represents the complete selected set.
    Existing references are retained; new file payloads are inserted; omitted
    existing rows are physically deleted from public.attachment.
    """
    payload = dict(files_by_field or {})
    unified_present = "attachments" in payload and payload.get("attachments") is not None
    submitted_fields: set[str] = set()
    retained_ids: set[int] = set()
    retained_paths: set[str] = set()
    retained_names: set[str] = set()

    if unified_present:
        submitted_fields.update(SPECS.keys())
        submitted_items = payload.get("attachments")
        submitted_items = submitted_items if isinstance(submitted_items, list) else [submitted_items]
        for item in submitted_items:
            _collect_retained_reference(item, retained_ids, retained_paths, retained_names)
    else:
        for field in SPECS:
            if field in payload and payload[field] is not None:
                submitted_fields.add(field)
                raw_items = payload[field]
                raw_items = raw_items if isinstance(raw_items, list) else [raw_items]
                for item in raw_items:
                    _collect_retained_reference(item, retained_ids, retained_paths, retained_names)

    current = get_attachments_for_entity(db, entity_type, entity_id)
    removed = []
    for row in current:
        kind_field = _field_for_file_kind(row.get("file_kind", ""))
        should_sync = unified_present or kind_field in submitted_fields
        retained = (
            int(row["attachment_id"]) in retained_ids
            or (row.get("storage_path") and row["storage_path"] in retained_paths)
            or (row.get("file_name") and row["file_name"] in retained_names)
        )
        if should_sync and not retained:
            removed.append(row)

    if removed:
        db.execute(
            text("""
                DELETE FROM public.attachment
                WHERE entity_type = :entity_type
                  AND entity_id = :entity_id
                  AND attachment_id IN :attachment_ids
            """).bindparams(bindparam("attachment_ids", expanding=True)),
            {
                "entity_type": entity_type,
                "entity_id": entity_id,
                "attachment_ids": [int(row["attachment_id"]) for row in removed],
            },
        )

    ready_files = read_all(payload)
    if ready_files:
        rows = save_files(entity_subdir, entity_code, ready_files)
        try:
            insert_attachments(db, volunteer_id, entity_type, entity_id, rows)
        except Exception:
            for row in rows:
                path = Path(settings.UPLOAD_DIR) / row["storage_path"]
                path.unlink(missing_ok=True)
            raise

    return get_attachments_for_entity(db, entity_type, entity_id)


def _collect_retained_reference(
    item: Any,
    retained_ids: set[int],
    retained_paths: set[str],
    retained_names: set[str],
) -> None:
    if isinstance(item, dict):
        has_new_payload = any(item.get(key) for key in (
            "base64", "data", "content", "base64Data", "base64String", "bytes", "file"
        ))
        raw_id = item.get("attachment_id") or item.get("id")
        if raw_id is not None:
            try:
                retained_ids.add(int(raw_id))
            except (TypeError, ValueError):
                raise _invalid("Invalid attachment_id in attachment selection.")
        if has_new_payload:
            return
        reference = item.get("url") or item.get("file_url") or ""
        match = re.search(r"/attachments/(\d+)", str(reference))
        if match:
            retained_ids.add(int(match.group(1)))
        storage_path = item.get("storage_path")
        file_name = item.get("file_name") or item.get("name")
        if storage_path:
            retained_paths.add(str(storage_path).strip())
        if file_name:
            retained_names.add(str(file_name).strip())
    elif isinstance(item, (int, float)):
        retained_ids.add(int(item))
    elif isinstance(item, str) and item.strip():
        value = item.strip()
        if value.isdigit():
            retained_ids.add(int(value))
        else:
            match = re.search(r"/attachments/(\d+)", value)
            if match:
                retained_ids.add(int(match.group(1)))
            elif value.startswith(("/uploads/", "uploads/")):
                retained_paths.add(value.removeprefix("/uploads/").removeprefix("uploads/"))
            elif len(value) < 256 and "/" not in value and "\\" not in value:
                retained_names.add(value)


def get_attachments_for_entity(
    db: Session,
    entity_type: str,
    entity_id: int,
) -> list[dict[str, Any]]:
    """Retrieve attachment metadata for one entity (hard-deleted rows are absent)."""
    rows = db.execute(text("""
        SELECT attachment_id, file_kind, file_name, storage_path,
               mime_type, size_bytes, caption
        FROM public.attachment
        WHERE entity_type = :entity_type
          AND entity_id = :entity_id
        ORDER BY attachment_id ASC
    """), {"entity_type": entity_type, "entity_id": entity_id}).mappings().all()

    result: list[dict[str, Any]] = []
    for row in rows:
        item = dict(row)
        storage_path = item.get("storage_path") or ""
        item["file_url"] = f"/api/attachments/{item['attachment_id']}"
        item["url"] = f"/uploads/{storage_path}" if storage_path else item["file_url"]
        result.append(item)
    return result


def attach_to_items(
    db: Session,
    entity_type: str,
    items: list[dict[str, Any]],
    id_key: str,
    include_legacy_fields: bool = True,
) -> None:
    """Batch-fetch attachments for records without N+1 queries.

    Awareness can pass include_legacy_fields=False to return only `attachments`.
    """
    if not items:
        return

    entity_ids = list(dict.fromkeys(
        item[id_key] for item in items if item.get(id_key) is not None
    ))
    if not entity_ids:
        for item in items:
            item["attachments"] = []
            if include_legacy_fields:
                item["photos"] = []
                item["videos"] = []
                item["documents"] = []
        return

    query = text("""
        SELECT attachment_id, entity_id, file_kind, file_name, storage_path,
               mime_type, size_bytes, caption
        FROM public.attachment
        WHERE entity_type = :entity_type
          AND entity_id IN :entity_ids
        ORDER BY attachment_id ASC
    """).bindparams(bindparam("entity_ids", expanding=True))

    rows = db.execute(query, {
        "entity_type": entity_type,
        "entity_ids": entity_ids,
    }).mappings().all()

    grouped: dict[int, list[dict[str, Any]]] = {}
    for row in rows:
        item = dict(row)
        record_id = item.pop("entity_id")
        storage_path = item.get("storage_path") or ""
        item["file_url"] = f"/api/attachments/{item['attachment_id']}"
        item["url"] = f"/uploads/{storage_path}" if storage_path else item["file_url"]
        grouped.setdefault(record_id, []).append(item)

    for record in items:
        selected = grouped.get(record.get(id_key), [])
        record["attachments"] = selected
        if include_legacy_fields:
            record["photos"] = [a for a in selected if a.get("file_kind") == "IMAGE"]
            record["videos"] = [a for a in selected if a.get("file_kind") == "VIDEO"]
            record["documents"] = [a for a in selected if a.get("file_kind") == "DOCUMENT"]


def split_attachments(att_list: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """Split a list of attachments into photos, videos, documents, and total attachments."""
    return {
        "attachments": att_list,
        "photos": [a for a in att_list if a.get("file_kind") == "IMAGE"],
        "videos": [a for a in att_list if a.get("file_kind") == "VIDEO"],
        "documents": [a for a in att_list if a.get("file_kind") == "DOCUMENT"],
    }


# ============================================================================
# Dual Parser for JSON and Multipart/Form-data
# ============================================================================

def _classify_media_item(item: Any, key_name: str = "") -> str:
    """Return legacy field name for an IMAGE, VIDEO, or DOCUMENT item."""
    if isinstance(item, dict):
        explicit = str(
            item.get("file_kind") or item.get("fileKind")
            or item.get("media_type") or item.get("mediaType") or ""
        ).upper().strip()
        explicit_map = {
            "IMAGE": "photos", "PHOTO": "photos", "PHOTOS": "photos",
            "VIDEO": "videos", "VIDEOS": "videos",
            "DOCUMENT": "documents", "DOC": "documents", "DOCUMENTS": "documents",
        }
        if explicit in explicit_map:
            return explicit_map[explicit]

    key = (key_name or "").lower().strip()
    if any(token in key for token in ("video", "vid", "mp4")):
        return "videos"
    if any(token in key for token in ("photo", "image", "pic", "img")):
        return "photos"
    if any(token in key for token in ("doc", "pdf", "manifest", "report", "sheet", "record", "prescription")):
        return "documents"

    name = ""
    mime = ""
    if hasattr(item, "filename"):
        name = getattr(item, "filename", "") or ""
        mime = (getattr(item, "content_type", "") or "").lower()
    elif isinstance(item, dict):
        name = str(item.get("file_name") or item.get("filename") or item.get("name") or item.get("fileName") or "")
        mime = str(item.get("mime_type") or item.get("mimeType") or item.get("type") or item.get("contentType") or "").lower()
    elif isinstance(item, str):
        value = item.strip()
        if value.startswith("data:"):
            mime = value.split(":", 1)[1].split(";", 1)[0].lower()

    ext = Path(name).suffix.lower()
    if mime.startswith("video/") or ext in SPECS["videos"].extensions:
        return "videos"
    if mime.startswith("image/") or ext in SPECS["photos"].extensions:
        return "photos"
    if mime.startswith(("application/", "text/")) or ext in SPECS["documents"].extensions:
        return "documents"
    raise _invalid("Could not determine attachment type. Supply file_kind as IMAGE, VIDEO, or DOCUMENT.")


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
    """Parse JSON or multipart payloads, preserving unified `attachments`.

    Awareness uses one `attachments` array. Other modules may continue using
    photos/videos/documents and retain backward compatibility.
    """
    import json

    content_type = request.headers.get("content-type", "").lower()
    fields: dict[str, Any] = {}
    legacy: dict[str, list[Any]] = {"photos": [], "videos": [], "documents": []}
    parsed = False

    def parse_value(value: Any) -> list[Any]:
        if isinstance(value, str):
            stripped = value.strip()
            if stripped.startswith(("[", "{")):
                try:
                    decoded = json.loads(stripped)
                    return decoded if isinstance(decoded, list) else [decoded]
                except (ValueError, TypeError):
                    return [value]
        return value if isinstance(value, list) else [value]

    def add_regular(key: str, value: Any) -> None:
        if key not in fields:
            fields[key] = value
        elif isinstance(fields[key], list):
            fields[key].append(value)
        else:
            fields[key] = [fields[key], value]

    def process_form_items(items) -> None:
        for key, value in items:
            normalized_key = key.lower().strip()
            base_key = re.sub(r"(\[\d*\]|\.\d+|_\d+)$", "", normalized_key)
            parsed_items = parse_value(value)

            # Keep unified attachments as one field, including IDs and metadata objects.
            if base_key == "attachments" or normalized_key.startswith("attachments["):
                fields.setdefault("attachments", [])
                fields["attachments"].extend(parsed_items)
                continue

            is_legacy_media = base_key in {
                "photos", "photo", "images", "image", "videos", "video",
                "documents", "document", "docs", "files",
            }
            upload_present = any(hasattr(v, "filename") for v in parsed_items)
            if is_legacy_media or upload_present:
                for media_item in parsed_items:
                    if media_item in (None, ""):
                        continue
                    field = _classify_media_item(media_item, base_key)
                    legacy[field].append(media_item)
                continue

            cleaned = None if isinstance(value, str) and value.strip() in ("", "null", "undefined", "None") else value
            add_regular(key, cleaned)

    if "multipart" in content_type or "application/x-www-form-urlencoded" in content_type:
        try:
            form = await request.form()
            process_form_items(form.multi_items())
            parsed = True
        except Exception:
            logger.exception("Could not parse multipart/form request")

    if not parsed:
        try:
            body = await request.json()
            if isinstance(body, dict):
                for key, value in body.items():
                    normalized_key = key.lower().strip()
                    if normalized_key == "attachments":
                        fields["attachments"] = None if value is None else parse_value(value)
                        continue
                    if normalized_key in {"photos", "photo", "images", "image", "videos", "video", "documents", "document", "docs"}:
                        for media_item in parse_value(value):
                            if media_item in (None, ""):
                                continue
                            legacy[_classify_media_item(media_item, normalized_key)].append(media_item)
                        continue
                    fields[key] = value
                parsed = True
            elif not body:
                parsed = True
        except Exception:
            pass

    if not parsed:
        try:
            form = await request.form()
            process_form_items(form.multi_items())
            parsed = True
        except Exception:
            pass

    if not parsed:
        try:
            raw_body = await request.body()
            if not raw_body:
                fields = dict(request.query_params)
        except Exception:
            fields = {}

    cleaned_fields = _clean_fields_for_validation(fields)
    # Legacy arrays remain available to modules whose schemas still use them.
    cleaned_fields["photos"] = legacy["photos"]
    cleaned_fields["videos"] = legacy["videos"]
    cleaned_fields["documents"] = legacy["documents"]

    try:
        return schema_cls.model_validate(cleaned_fields)
    except ValidationError as exc:
        raise RequestValidationError(errors=exc.errors()) from exc
    except Exception as exc:
        logger.exception("Error validating payload for %s: %s", schema_cls.__name__, exc)
        raise RequestValidationError(
            errors=[{"loc": ["body"], "msg": str(exc), "type": "value_error"}]
        ) from exc
