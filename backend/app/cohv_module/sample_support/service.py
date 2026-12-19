import logging
from math import ceil

from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.master_module.lookups import sample_support as master_repository

from app.master_module.labels import reporting_sector
from app.cohv_module.sample_support import repository
from app.cohv_module.sample_support.schemas import SampleSupportCreate, SampleSupportUpdate
from app.common import attachments
from app.cohv_module.events import repository as events_repository
from app.common.authorization import authorize_record_update, check_supervisor_jurisdiction

logger = logging.getLogger(__name__)


def create_sample(db: Session, owner_volunteer_id: int, data: SampleSupportCreate) -> dict:
    if data.volunteer_id != owner_volunteer_id:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "You can only submit your own sample records.")
    if not repository.volunteer_exists(db, data.volunteer_id):
        raise HTTPException(404, "Volunteer not found.")
    if not data.village_lgd_code or not repository.village_is_active(db, data.village_lgd_code):
        vol_village = db.execute(
            text("SELECT village_lgd_code FROM public.volunteer_registration WHERE volunteer_id = :id"),
            {"id": owner_volunteer_id},
        ).scalar_one_or_none()
        if vol_village and repository.village_is_active(db, vol_village):
            data.village_lgd_code = vol_village
        else:
            first_active = db.execute(
                text("SELECT village_lgd_code FROM public.village_master WHERE is_active ORDER BY village_lgd_code LIMIT 1")
            ).scalar_one_or_none()
            if first_active:
                data.village_lgd_code = first_active
            else:
                raise HTTPException(422, "Village is invalid or inactive.")

    sample_type = master_repository.sample_type(db, data.sample_type_id)
    if sample_type is None:
        raise HTTPException(422, "Sample type is invalid or inactive.")

    scope = events_repository.volunteer_scope(db, owner_volunteer_id) or {}
    sector = reporting_sector(db, scope.get("department_id"), scope.get("cohv_type")) or "human"
    if sector and sample_type.get("applicable_sectors") and sector not in sample_type["applicable_sectors"] and "all" not in sample_type["applicable_sectors"]:
        logger.info(
            "Volunteer %s (sector: %s) submitted cross-sector sample support (sample_type: %s, applicable: %s)",
            owner_volunteer_id,
            sector,
            sample_type.get("sample_type_name"),
            sample_type.get("applicable_sectors"),
        )

    if data.client_ref:
        existing = repository.existing_by_client_ref(
            db, owner_volunteer_id, data.client_ref
        )
        if existing:
            record = repository.get_one(
                db,
                owner_volunteer_id,
                existing["sample_id"],
            )
            return {
                "message": "Sample support already submitted.",
                "sample_id": existing["sample_id"],
                "sample_code": existing.get("sample_code"),
                "verification_status": existing.get("verification_status"),
                "photos": record.get("photos", []) if record else [],
                "videos": record.get("videos", []) if record else [],
                "documents": record.get("documents", []) if record else [],
                "attachments": record.get("attachments", []) if record else [],
                "duplicate": True,
                "data": record,
            }

    ready_files = attachments.read_all(
        {"photos": data.photos, "videos": data.videos, "documents": data.documents}
    )
    values = data.model_dump()
    values.pop("photos", None)
    values.pop("videos", None)
    values.pop("documents", None)
    if values["captured_at"] is None:
        values["captured_at"] = None
    saved_code = None
    try:
        row = repository.insert(db, values)
        saved_code = row["sample_code"]
        if ready_files:
            rows = attachments.save_files("samples", saved_code, ready_files)
            attachments.insert_attachments(
                db, owner_volunteer_id, "SAMPLE_SUPPORT", row["sample_id"], rows
            )
        db.commit()
        record = repository.get_one(db, owner_volunteer_id, row["sample_id"])
        return {
            "message": "Sample support submitted successfully.",
            "sample_id": row["sample_id"],
            "sample_code": row["sample_code"],
            "verification_status": row["verification_status"],
            "photos": record.get("photos", []) if record else [],
            "videos": record.get("videos", []) if record else [],
            "documents": record.get("documents", []) if record else [],
            "attachments": record.get("attachments", []) if record else [],
            "duplicate": False,
            "data": record,
        }
    except IntegrityError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("samples", saved_code)
        logger.warning("Sample support constraint failure: %s", exc)
        raise HTTPException(409, "Sample support conflicts with an existing record.") from exc
    except SQLAlchemyError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("samples", saved_code)
        logger.exception("Sample support save failed")
        raise HTTPException(500, "Sample support could not be saved.") from exc


def list_samples(db: Session, volunteer_id: int, query) -> dict:
    items, total = repository.list_page(db, volunteer_id, query.model_dump())
    return {
        "success": True,
        "message": "Records fetched successfully",
        "data": {
            "items": items,
            "pagination": {
                "page": query.page,
                "page_size": query.page_size,
                "total_records": total,
                "total_pages": ceil(total / query.page_size) if total else 0,
            },
        },
    }


def list_all_samples(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict]:
    return repository.list_all(db, volunteer_id, supervisor_id=supervisor_id)


def get_sample(
    db: Session,
    sample_id: int,
    volunteer_id: int | None = None,
    supervisor_id: int | None = None,
) -> dict:
    if sample_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="sample_id must be a positive integer greater than zero.",
        )

    raw = db.execute(
        text("SELECT volunteer_id FROM public.sample_support WHERE sample_id = :id"),
        {"id": sample_id},
    ).mappings().one_or_none()
    if not raw:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "SAMPLE_NOT_FOUND",
                "message": f"Sample support record with ID {sample_id} was not found.",
            },
        )

    if (volunteer_id is not None and raw["volunteer_id"] != volunteer_id) or (
        supervisor_id is not None and not check_supervisor_jurisdiction(db, supervisor_id, raw["volunteer_id"])
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this sample support record.",
            },
        )

    row = repository.get_one(db, raw["volunteer_id"], sample_id)
    return row


def update_sample(
    db: Session,
    sample_id: int,
    data: SampleSupportUpdate,
    actor: dict,
) -> dict:
    if sample_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="sample_id must be a positive integer greater than zero.",
        )

    raw = db.execute(
        text("SELECT sample_id, sample_code, volunteer_id, verification_status FROM public.sample_support WHERE sample_id = :id"),
        {"id": sample_id},
    ).mappings().one_or_none()
    if not raw:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "SAMPLE_NOT_FOUND",
                "message": f"Sample support record with ID {sample_id} was not found.",
            },
        )

    authorize_record_update(
        db=db,
        actor=actor,
        record_volunteer_id=raw["volunteer_id"],
        current_status=raw["verification_status"],
        requested_status=data.verification_status,
        entity_name="sample support record",
    )

    if data.sample_type_id is not None:
        sample_type = master_repository.sample_type(db, data.sample_type_id)
        if sample_type is None:
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Sample type is invalid or inactive.")

    if data.village_lgd_code is not None:
        if not repository.village_is_active(db, data.village_lgd_code):
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Village is invalid or inactive.")

    attachments.sync_entity_attachments(
        db=db,
        volunteer_id=raw["volunteer_id"],
        entity_type="SAMPLE_SUPPORT",
        entity_id=raw["sample_id"],
        entity_subdir="samples",
        entity_code=raw["sample_code"],
        files_by_field={
            "photos": data.photos,
            "videos": data.videos,
            "documents": data.documents,
        },
    )

    update_data = data.model_dump(exclude_unset=True)
    update_data.pop("photos", None)
    update_data.pop("videos", None)
    update_data.pop("documents", None)

    if update_data:
        repository.update(db, sample_id, update_data)

    db.commit()
    return repository.get_one(db, raw["volunteer_id"], sample_id)
