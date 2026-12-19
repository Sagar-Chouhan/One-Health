import logging
from math import ceil

from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.master_module.lookups import awareness as master_repository

from app.master_module.labels import reporting_sector
from app.cohv_module.awareness import repository
from app.cohv_module.awareness.schemas import AwarenessActivityCreate, AwarenessActivityUpdate
from app.common import attachments
from app.cohv_module.events import repository as events_repository
from app.common.authorization import authorize_record_update, check_supervisor_jurisdiction

logger = logging.getLogger(__name__)


def create_activity(db: Session, volunteer_id: int, data: AwarenessActivityCreate) -> dict:
    activity = master_repository.active_activity(db, data.awareness_activity_id)
    if activity is None:
        raise HTTPException(422, "Awareness activity is invalid or inactive.")

    scope = events_repository.volunteer_scope(db, volunteer_id)
    if scope is None or scope["cohv_type"] is None:
        raise HTTPException(404, "Volunteer not found.")
    sector = reporting_sector(db, scope.get("department_id"), scope["cohv_type"])
    if sector and activity.get("applicable_sectors") and sector not in activity["applicable_sectors"] and "all" not in activity["applicable_sectors"]:
        logger.info(
            "Volunteer %s (sector: %s) submitted cross-sector awareness activity (activity_id: %s, applicable: %s)",
            volunteer_id,
            sector,
            activity.get("awareness_activity_id"),
            activity.get("applicable_sectors"),
        )
    if not repository.active_village(db, data.village_lgd_code):
        raise HTTPException(422, "Village is invalid or inactive.")
    topics = []
    if data.awareness_topic_id:
        topics = master_repository.active_topics(db, data.awareness_topic_id)
        found_ids = {t["awareness_topic_id"] for t in topics}
        for tid in data.awareness_topic_id:
            if tid not in found_ids:
                raise HTTPException(422, f"Awareness topic ID {tid} is invalid or inactive.")
        if any(t.get("is_other") for t in topics) and not data.topic_other:
            raise HTTPException(422, "topic_other is required for the selected topic.")
    departments = []
    if data.department_id:
        departments = master_repository.active_departments(db, data.department_id)
        found_dept_ids = {d["department_id"] for d in departments}
        for did in data.department_id:
            if did not in found_dept_ids:
                raise HTTPException(422, f"Department ID {did} is invalid or inactive.")
        if any(d.get("is_other") for d in departments) and not data.department_other:
            raise HTTPException(422, "department_other is required for the selected department.")
    if data.client_ref:
        existing = repository.existing_by_client_ref(db, volunteer_id, data.client_ref)
        if existing:
            full_existing = repository.get_by_id(db, existing["awareness_id"])
            return {
                "message": "Awareness activity already submitted.",
                **(full_existing or existing),
                "duplicate": True,
            }

    ready_files = attachments.read_all(
        {"photos": data.photos, "videos": data.videos, "documents": data.documents}
    )
    values = data.model_dump()
    values.pop("photos", None)
    values.pop("videos", None)
    values.pop("documents", None)
    if values.get("awareness_topic_id") is None:
        values["awareness_topic_id"] = []
    saved_code = None
    try:
        row = repository.insert(db, volunteer_id, values)
        saved_code = row["awareness_code"]
        if ready_files:
            rows = attachments.save_files("awareness", saved_code, ready_files)
            repository.insert_attachments(db, volunteer_id, row["awareness_id"], rows)
        db.commit()

        # Query the persisted record directly from DB to get resolved master names & attachments
        record = repository.get_by_id(db, row["awareness_id"])
        if not record:
            record = row

        return {
            "message": "Awareness activity submitted successfully.",
            **record,
            "topic_id": record.get("awareness_topic_id", []),
            "topic_ids": record.get("awareness_topic_id", []),
            "topic_name": record.get("awareness_topic_name", []),
            "department_ids": record.get("department_id", []),
            "activity_name": record.get("awareness_activity_name"),
            "remarks": record.get("description"),
            "duplicate": False,
        }
    except IntegrityError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("awareness", saved_code)
        logger.warning("Awareness activity constraint failure: %s", exc)
        raise HTTPException(409, "Awareness activity conflicts with an existing record.") from exc
    except SQLAlchemyError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("awareness", saved_code)
        logger.exception("Awareness activity save failed")
        raise HTTPException(500, "Awareness activity could not be saved.") from exc
    except Exception as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("awareness", saved_code)
        logger.exception("Awareness activity unexpected failure: %s", exc)
        raise HTTPException(500, "Awareness activity could not be saved.") from exc


def list_activities(db: Session, volunteer_id: int, query) -> dict:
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


def list_all_activities(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict]:
    return repository.list_all(db, volunteer_id, supervisor_id=supervisor_id)


def get_activity_by_id(
    db: Session,
    awareness_id: int,
    volunteer_id: int | None = None,
    supervisor_id: int | None = None,
) -> dict:
    if awareness_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="awareness_id must be a positive integer greater than zero.",
        )

    record = repository.get_by_id(db, awareness_id)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "AWARENESS_NOT_FOUND",
                "message": f"Awareness activity with ID {awareness_id} was not found.",
            },
        )

    if (volunteer_id is not None and record["volunteer_id"] != volunteer_id) or (
        supervisor_id is not None and not check_supervisor_jurisdiction(db, supervisor_id, record["volunteer_id"])
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this awareness activity.",
            },
        )

    return record


def update_activity(
    db: Session,
    awareness_id: int,
    data: AwarenessActivityUpdate,
    actor: dict,
) -> dict:
    if awareness_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="awareness_id must be a positive integer greater than zero.",
        )

    raw = db.execute(
        text("SELECT awareness_id, awareness_code, volunteer_id, verification_status, department_other, topic_other FROM public.awareness_activity WHERE awareness_id = :id"),
        {"id": awareness_id},
    ).mappings().one_or_none()
    if not raw:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "AWARENESS_NOT_FOUND",
                "message": f"Awareness activity with ID {awareness_id} was not found.",
            },
        )

    # Determine target status:
    # Volunteers cannot set arbitrary status; saving an edit transitions to 'EDITED'.
    # If supervisor/admin supplies a specific status, honor it; otherwise content update transitions to 'EDITED'.
    target_status = "EDITED"
    if actor.get("role") != "COHV" and data.verification_status is not None:
        target_status = data.verification_status

    authorize_record_update(
        db=db,
        actor=actor,
        record_volunteer_id=raw["volunteer_id"],
        current_status=raw["verification_status"],
        requested_status=target_status,
        entity_name="awareness activity",
    )

    if data.awareness_activity_id is not None:
        act = master_repository.active_activity(db, data.awareness_activity_id)
        if act is None:
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Awareness activity is invalid or inactive.")

    if data.village_lgd_code is not None:
        if not repository.active_village(db, data.village_lgd_code):
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "Village is invalid or inactive.")

    if data.awareness_topic_id is not None:
        if data.awareness_topic_id:
            topics = master_repository.active_topics(db, data.awareness_topic_id)
            found_ids = {t["awareness_topic_id"] for t in topics}
            for tid in data.awareness_topic_id:
                if tid not in found_ids:
                    raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Awareness topic ID {tid} is invalid or inactive.")
            if any(t.get("is_other") for t in topics) and not (data.topic_other or raw.get("topic_other")):
                raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "topic_other is required for the selected topic.")

    if data.department_id is not None:
        if data.department_id:
            departments = master_repository.active_departments(db, data.department_id)
            found_dept_ids = {d["department_id"] for d in departments}
            for did in data.department_id:
                if did not in found_dept_ids:
                    raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Department ID {did} is invalid or inactive.")
            if any(d.get("is_other") for d in departments) and not (data.department_other or raw.get("department_other")):
                raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "department_other is required for the selected department.")

    attachments.sync_entity_attachments(
        db=db,
        volunteer_id=raw["volunteer_id"],
        entity_type="AWARENESS_ACTIVITY",
        entity_id=raw["awareness_id"],
        entity_subdir="awareness",
        entity_code=raw["awareness_code"],
        files_by_field={
            "photos": data.photos,
            "videos": data.videos,
            "documents": data.documents,
        },
    )

    try:

        update_data = data.model_dump(exclude_unset=True)
        update_data.pop("photos", None)
        update_data.pop("videos", None)
        update_data.pop("documents", None)

        # Persist the determined target status in the same transaction
        update_data["verification_status"] = target_status

        repository.update(db, awareness_id, update_data)
        db.commit()
    except (IntegrityError, SQLAlchemyError) as exc:
        db.rollback()
        logger.exception("Awareness activity update failed for awareness_id=%s", awareness_id)
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, "Awareness activity could not be updated.") from exc
    except HTTPException:
        db.rollback()
        raise
    except Exception as exc:
        db.rollback()
        logger.exception("Awareness activity update unexpected failure for awareness_id=%s", awareness_id)
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, "Awareness activity could not be updated.") from exc

    return repository.get_by_id(db, awareness_id)
