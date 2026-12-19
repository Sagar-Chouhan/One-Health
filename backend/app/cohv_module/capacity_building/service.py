"""Capacity Building service layer.

Implements business logic, validations, idempotency handling, and transactions
for Training Master, Training Imparted, and Training Attended.
"""

import logging
from typing import Any
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from sqlalchemy import text
from app.master_module.lookups import capacity_building as master_repository

from app.cohv_module.capacity_building import repository
from app.cohv_module.capacity_building.schemas import (
    TrainingAttendedCreate,
    TrainingAttendedUpdate,
    TrainingImpartedCreate,
    TrainingImpartedUpdate,
)
from app.common import attachments
from app.common.authorization import authorize_record_update

logger = logging.getLogger(__name__)


# ============================================================================
# Training Imparted Service
# ============================================================================

def create_training_imparted(
    db: Session,
    owner_volunteer_id: int,
    data: TrainingImpartedCreate,
) -> dict[str, Any]:
    """Validate and insert a new training imparted record.

    Ensures the volunteer exists, the training type is valid and active,
    and handles idempotent submission via client_ref.
    """
    if not repository.volunteer_exists(db, owner_volunteer_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volunteer not found.",
        )

    training_master = master_repository.get_active_training_master(db, data.training_id)
    if not training_master:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Training type is invalid or inactive.",
        )

    # Check idempotency via client_ref
    if data.client_ref:
        existing = repository.imparted_existing_by_client_ref(
            db, owner_volunteer_id, data.client_ref
        )
        if existing:
            record = repository.get_training_imparted_by_id(
                db, existing["training_imparted_id"], owner_volunteer_id
            )
            return {
                "success": True,
                "message": "Training imparted record already submitted.",
                "data": record,
            }

    ready_files = attachments.read_all(
        {"photos": data.photos, "videos": data.videos, "documents": data.documents}
    )
    values = data.model_dump()
    values.pop("photos", None)
    values.pop("videos", None)
    values.pop("documents", None)
    saved_code = None
    try:
        row = repository.insert_training_imparted(
            db, owner_volunteer_id, values
        )
        record_id = row["training_imparted_id"]
        saved_code = row["training_imparted_code"]
        if ready_files:
            rows = attachments.save_files("training_imparted", saved_code, ready_files)
            attachments.insert_attachments(
                db, owner_volunteer_id, "TRAINING_IMPARTED", record_id, rows
            )
        db.commit()
        record = repository.get_training_imparted_by_id(
            db, record_id, owner_volunteer_id
        )
        return {
            "success": True,
            "message": "Training imparted record created successfully",
            "data": record,
        }
    except IntegrityError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("training_imparted", saved_code)
        logger.warning("Training imparted constraint failure: %s", exc)
        if data.client_ref:
            existing = repository.imparted_existing_by_client_ref(
                db, owner_volunteer_id, data.client_ref
            )
            if existing:
                record = repository.get_training_imparted_by_id(
                    db, existing["training_imparted_id"], owner_volunteer_id
                )
                return {
                    "success": True,
                    "message": "Training imparted record already submitted.",
                    "data": record,
                }
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Training imparted record conflicts with an existing record.",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("training_imparted", saved_code)
        logger.exception("Training imparted save failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Training imparted record could not be saved.",
        ) from exc


def get_training_imparted(
    db: Session,
    training_imparted_id: int,
    owner_volunteer_id: int,
) -> dict[str, Any]:
    """Retrieve a single training imparted record by ID, verifying ownership."""
    record = repository.get_training_imparted_by_id(
        db, training_imparted_id, owner_volunteer_id
    )
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training imparted record not found.",
        )
    return {
        "success": True,
        "message": "Training imparted record fetched successfully",
        "data": record,
    }


def list_training_imparted(
    db: Session,
    owner_volunteer_id: int,
    filters: dict[str, Any],
    limit: int = 20,
    offset: int = 0,
) -> dict[str, Any]:
    """List paginated training imparted records belonging to the authenticated volunteer."""
    if filters.get("date_from") and filters.get("date_to"):
        if filters["date_from"] > filters["date_to"]:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="date_from cannot be greater than date_to.",
            )

    items, total = repository.list_training_imparted(
        db=db,
        volunteer_id=owner_volunteer_id,
        filters=filters,
        limit=limit,
        offset=offset,
    )
    return {
        "success": True,
        "message": "Training imparted records fetched successfully",
        "data": {
            "total": total,
            "limit": limit,
            "offset": offset,
            "items": items,
        },
    }


# ============================================================================
# Training Attended Service
# ============================================================================

def create_training_attended(
    db: Session,
    owner_volunteer_id: int,
    data: TrainingAttendedCreate,
) -> dict[str, Any]:
    """Validate and insert a new training attended record.

    Ensures the volunteer exists, the training type is valid and active,
    and handles idempotent submission via client_ref.
    """
    if not repository.volunteer_exists(db, owner_volunteer_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volunteer not found.",
        )

    training_master = master_repository.get_active_training_master(db, data.training_id)
    if not training_master:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Training type is invalid or inactive.",
        )

    # Check idempotency via client_ref
    if data.client_ref:
        existing = repository.attended_existing_by_client_ref(
            db, owner_volunteer_id, data.client_ref
        )
        if existing:
            record = repository.get_training_attended_by_id(
                db, existing["training_attended_id"], owner_volunteer_id
            )
            return {
                "success": True,
                "message": "Training attended record already submitted.",
                "data": record,
            }

    ready_files = attachments.read_all(
        {"photos": data.photos, "videos": data.videos, "documents": data.documents}
    )
    values = data.model_dump()
    values.pop("photos", None)
    values.pop("videos", None)
    values.pop("documents", None)
    saved_code = None
    try:
        row = repository.insert_training_attended(
            db, owner_volunteer_id, values
        )
        record_id = row["training_attended_id"]
        saved_code = row["training_attended_code"]
        if ready_files:
            rows = attachments.save_files("training_attended", saved_code, ready_files)
            attachments.insert_attachments(
                db, owner_volunteer_id, "TRAINING_ATTENDED", record_id, rows
            )
        db.commit()
        record = repository.get_training_attended_by_id(
            db, record_id, owner_volunteer_id
        )
        return {
            "success": True,
            "message": "Training attended record created successfully",
            "data": record,
        }
    except IntegrityError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("training_attended", saved_code)
        logger.warning("Training attended constraint failure: %s", exc)
        if data.client_ref:
            existing = repository.attended_existing_by_client_ref(
                db, owner_volunteer_id, data.client_ref
            )
            if existing:
                record = repository.get_training_attended_by_id(
                    db, existing["training_attended_id"], owner_volunteer_id
                )
                return {
                    "success": True,
                    "message": "Training attended record already submitted.",
                    "data": record,
                }
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Training attended record conflicts with an existing record.",
        ) from exc
    except SQLAlchemyError as exc:
        db.rollback()
        if saved_code:
            attachments.delete_files("training_attended", saved_code)
        logger.exception("Training attended save failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Training attended record could not be saved.",
        ) from exc


def get_training_attended(
    db: Session,
    training_attended_id: int,
    owner_volunteer_id: int,
) -> dict[str, Any]:
    """Retrieve a single training attended record by ID, verifying ownership."""
    record = repository.get_training_attended_by_id(
        db, training_attended_id, owner_volunteer_id
    )
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training attended record not found.",
        )
    return {
        "success": True,
        "message": "Training attended record fetched successfully",
        "data": record,
    }


def list_training_attended(
    db: Session,
    owner_volunteer_id: int,
    filters: dict[str, Any],
    limit: int = 20,
    offset: int = 0,
) -> dict[str, Any]:
    """List paginated training attended records belonging to the authenticated volunteer."""
    if filters.get("date_from") and filters.get("date_to"):
        if filters["date_from"] > filters["date_to"]:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="date_from cannot be greater than date_to.",
            )

    items, total = repository.list_training_attended(
        db=db,
        volunteer_id=owner_volunteer_id,
        filters=filters,
        limit=limit,
        offset=offset,
    )
    return {
        "success": True,
        "message": "Training attended records fetched successfully",
        "data": {
            "total": total,
            "limit": limit,
            "offset": offset,
            "items": items,
        },
    }


def update_training_imparted(
    db: Session,
    training_imparted_id: int,
    data: TrainingImpartedUpdate,
    actor: dict,
) -> dict[str, Any]:
    if training_imparted_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="training_imparted_id must be a positive integer greater than zero.",
        )

    raw = db.execute(
        text("SELECT training_imparted_id, training_imparted_code, volunteer_id, verification_status FROM public.training_imparted WHERE training_imparted_id = :id"),
        {"id": training_imparted_id},
    ).mappings().one_or_none()
    if not raw:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "TRAINING_IMPARTED_NOT_FOUND",
                "message": f"Training imparted record with ID {training_imparted_id} was not found.",
            },
        )

    authorize_record_update(
        db=db,
        actor=actor,
        record_volunteer_id=raw["volunteer_id"],
        current_status=raw["verification_status"],
        requested_status=data.verification_status,
        entity_name="training imparted record",
    )

    if data.training_id is not None:
        training_master = master_repository.get_active_training_master(db, data.training_id)
        if not training_master:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Training type is invalid or inactive.",
            )

    attachments.sync_entity_attachments(
        db=db,
        volunteer_id=raw["volunteer_id"],
        entity_type="TRAINING_IMPARTED",
        entity_id=raw["training_imparted_id"],
        entity_subdir="training_imparted",
        entity_code=raw["training_imparted_code"],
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

    if actor.get("role") == "COHV":
        update_data["verification_status"] = "EDITED"

    if update_data:
        repository.update_training_imparted(db, training_imparted_id, update_data)

    db.commit()
    record = repository.get_training_imparted_by_id(db, training_imparted_id)
    return {
        "success": True,
        "message": "Training imparted record updated successfully",
        "data": record,
    }


def update_training_attended(
    db: Session,
    training_attended_id: int,
    data: TrainingAttendedUpdate,
    actor: dict,
) -> dict[str, Any]:
    if training_attended_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="training_attended_id must be a positive integer greater than zero.",
        )

    raw = db.execute(
        text("SELECT training_attended_id, training_attended_code, volunteer_id, verification_status FROM public.training_attended WHERE training_attended_id = :id"),
        {"id": training_attended_id},
    ).mappings().one_or_none()
    if not raw:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "TRAINING_ATTENDED_NOT_FOUND",
                "message": f"Training attended record with ID {training_attended_id} was not found.",
            },
        )

    authorize_record_update(
        db=db,
        actor=actor,
        record_volunteer_id=raw["volunteer_id"],
        current_status=raw["verification_status"],
        requested_status=data.verification_status,
        entity_name="training attended record",
    )

    if data.training_id is not None:
        training_master = master_repository.get_active_training_master(db, data.training_id)
        if not training_master:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Training type is invalid or inactive.",
            )

    attachments.sync_entity_attachments(
        db=db,
        volunteer_id=raw["volunteer_id"],
        entity_type="TRAINING_ATTENDED",
        entity_id=raw["training_attended_id"],
        entity_subdir="training_attended",
        entity_code=raw["training_attended_code"],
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

    if actor.get("role") == "COHV":
        update_data["verification_status"] = "EDITED"

    if update_data:
        repository.update_training_attended(db, training_attended_id, update_data)

    db.commit()
    record = repository.get_training_attended_by_id(db, training_attended_id)
    return {
        "success": True,
        "message": "Training attended record updated successfully",
        "data": record,
    }
