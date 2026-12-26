"""Lazy disk-cached WebP thumbnail generation for image attachments."""
import logging
import os
from pathlib import Path
from uuid import uuid4

from app.config.settings import settings

logger = logging.getLogger(__name__)

THUMB_DIR_NAME = "_thumbs"
THUMB_MAX_PX = 400
THUMB_QUALITY = 75


def thumbnail_path(attachment_id: int) -> Path:
    return settings.UPLOAD_DIR.resolve() / THUMB_DIR_NAME / f"{int(attachment_id)}.webp"


def ensure_thumbnail(attachment_id: int, source_path: Path) -> Path | None:
    """Return the cached WebP thumbnail path, generating it atomically if missing.

    Returns None when Pillow is unavailable or the source file cannot be decoded,
    allowing callers to fall back gracefully to the original image.
    """
    dest = thumbnail_path(attachment_id)
    try:
        if dest.is_file() and dest.stat().st_size > 0:
            if dest.stat().st_mtime >= source_path.stat().st_mtime:
                return dest
    except OSError:
        return None

    try:
        from PIL import Image, ImageOps
    except ImportError:
        logger.warning("Pillow is not installed; skipping thumbnail generation.")
        return None

    tmp_path: Path | None = None
    try:
        with Image.open(source_path) as img:
            img = ImageOps.exif_transpose(img)
            if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
                img = img.convert("RGBA")
            elif img.mode != "RGB":
                img = img.convert("RGB")
            img.thumbnail((THUMB_MAX_PX, THUMB_MAX_PX), Image.Resampling.LANCZOS)

            dest.parent.mkdir(parents=True, exist_ok=True)
            tmp_path = dest.with_name(f".{dest.stem}.{uuid4().hex}.tmp")
            img.save(tmp_path, format="WEBP", quality=THUMB_QUALITY, method=4)
            os.replace(tmp_path, dest)
            tmp_path = None
        return dest
    except Exception as exc:
        logger.warning("Could not generate thumbnail for attachment %s: %s", attachment_id, exc)
        return None
    finally:
        if tmp_path is not None:
            try:
                tmp_path.unlink(missing_ok=True)
            except OSError:
                pass
