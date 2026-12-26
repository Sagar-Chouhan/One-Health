import logging
from math import ceil

from fastapi import HTTPException, status
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session
from app.master_module.lookups.referrals import validate_facility

from app.common.authorization import check_supervisor_jurisdiction
from app.common import attachments

from datetime import datetime, timezone

from app.cohv_module.referrals.model import (
    Referral,
)
from app.cohv_module.referrals.schema import ReferralCreate, ReferralUpdate

logger = logging.getLogger(__name__)


def list_referrals(
    db: Session,
    *,
    owner_volunteer_id: int,
    query,
) -> dict:
    filters = query.model_dump()
    if filters["volunteer_id"] not in (None, owner_volunteer_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only list your own referrals.",
        )

    conditions = ["r.volunteer_id = :owner_volunteer_id"]
    params = {
        "owner_volunteer_id": owner_volunteer_id,
        "limit": query.page_size,
        "offset": (query.page - 1) * query.page_size,
    }
    for clause, key in (
        ("r.referral_id = :referral_id", "referral_id"),
        ("vh.state_lgd_code = :state_lgd_code", "state_lgd_code"),
        ("vh.district_lgd_code = :district_lgd_code", "district_lgd_code"),
        ("r.village_lgd_code = :village_lgd_code", "village_lgd_code"),
        ("r.referral_stream = :referral_stream", "referral_stream"),
        ("r.referral_facility_id = :referral_facility_id", "referral_facility_id"),
        ("r.is_followed_up = :is_followed_up", "is_followed_up"),
        ("r.verification_status = :verification_status", "verification_status"),
        ("r.referral_date >= :from_date", "from_date"),
        ("r.referral_date <= :to_date", "to_date"),
    ):
        if filters.get(key) is not None:
            conditions.append(clause)
            params[key] = filters[key]

    if filters.get("search"):
        conditions.append(
            "(r.referral_code ILIKE :search "
            "OR vr.volunteer_name ILIKE :search "
            "OR r.client_ref ILIKE :search "
            "OR vh.village_name ILIKE :search)"
        )
        params["search"] = f"%{filters['search']}%"

    where = " AND ".join(conditions)
    sort_column = {
        "referral_date": "r.referral_date",
        "created_at": "r.created_at",
    }[query.sort_by]
    direction = "ASC" if query.sort_order == "asc" else "DESC"
    from_sql = """
        FROM public.referral r
        JOIN public.volunteer_registration vr ON vr.volunteer_id = r.volunteer_id
        JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = r.village_lgd_code
        JOIN public.referral_facility_master rfm
          ON rfm.referral_facility_id = r.referral_facility_id
         AND rfm.referral_stream = r.referral_stream
    """
    total = db.execute(
        text(f"SELECT COUNT(*) {from_sql} WHERE {where}"),
        params,
    ).scalar_one()
    rows = db.execute(
        text(
            f"""
            SELECT r.referral_id, r.referral_code, r.volunteer_id,
                   vr.volunteer_name, r.referral_stream,
                   r.referral_facility_id, rfm.referral_facility_name,
                   r.referral_institution_name,
                   r.village_lgd_code, vh.village_name,
                   vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
                   r.event_date, r.referral_date, r.reason, r.description, r.is_followed_up,
                   r.verification_status, r.created_at
            {from_sql}
            WHERE {where}
            ORDER BY {sort_column} {direction}, r.referral_id DESC
            LIMIT :limit OFFSET :offset
            """
        ),
        params,
    ).mappings().all()
    items = [dict(row) for row in rows]
    if items:
        _add_referral_attachments(db, owner_volunteer_id, items)
    return {
        "success": True,
        "message": "Records fetched successfully",
        "data": {
            "items": items,
            "pagination": {
                "page": query.page,
                "page_size": query.page_size,
                "total_records": int(total),
                "total_pages": ceil(total / query.page_size) if total else 0,
            },
        },
    }


def list_all_referrals(
    db: Session,
    owner_volunteer_id: int | None = None,
    supervisor_id: int | None = None,
    limit: int | None = 200,
) -> list[dict]:
    where_clauses = []
    params: dict = {"limit": limit}

    if owner_volunteer_id is not None:
        where_clauses.append("r.volunteer_id = :volunteer_id")
        params["volunteer_id"] = owner_volunteer_id
    if supervisor_id is not None:
        where_clauses.append("vr.supervisor_id = :supervisor_id")
        params["supervisor_id"] = supervisor_id

    where_sql = f"WHERE {' AND '.join(where_clauses)}" if where_clauses else ""

    rows = db.execute(
        text(
            f"""
            SELECT r.referral_id, r.referral_code, r.volunteer_id,
                   vr.volunteer_name, r.referral_stream,
                   r.referral_facility_id, rfm.referral_facility_name,
                   r.referral_institution_name,
                   r.village_lgd_code, vh.village_name,
                   vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
                   r.event_date, r.referral_date, r.reason, r.description, r.is_followed_up,
                   r.verification_status, r.created_at
            FROM public.referral r
            LEFT JOIN public.volunteer_registration vr
              ON vr.volunteer_id = r.volunteer_id
            LEFT JOIN public.v_village_hierarchy vh
              ON vh.village_lgd_code = r.village_lgd_code
            LEFT JOIN public.referral_facility_master rfm
              ON rfm.referral_facility_id = r.referral_facility_id
             AND rfm.referral_stream = r.referral_stream
            {where_sql}
            ORDER BY r.referral_date DESC, r.referral_id DESC
            LIMIT :limit
            """
        ),
        params,
    ).mappings().all()
    items = [dict(row) for row in rows]
    if items:
        _add_referral_attachments(db, owner_volunteer_id, items)
    return items


def get_referral_by_id(
    db: Session,
    referral_id: int,
    *,
    volunteer_id: int | None = None,
    supervisor_id: int | None = None,
) -> dict:
    """Retrieve a single referral by referral_id with comprehensive server-side validations."""
    # 1. Server-side validation: referral_id must be a positive integer
    if referral_id is None or referral_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "code": "INVALID_REFERRAL_ID",
                "message": "Referral ID must be a positive integer greater than zero.",
            },
        )

    # 2. Query database for referral details
    query = text(
        """
        SELECT r.referral_id, r.referral_code, r.volunteer_id,
               vr.volunteer_name, vr.volunteer_code, vr.supervisor_id,
               r.client_ref, r.device_id,
               r.referral_stream, r.referral_facility_id, rfm.referral_facility_name,
               r.referral_institution_name,
               rfm.is_other AS facility_is_other,
               r.event_report_id, r.village_lgd_code, vh.village_name,
               vh.gram_panchayat_name, vh.block_name, vh.district_name, vh.state_name,
               vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
               r.event_date, r.referral_date, r.reason, r.description,
               r.is_followed_up, r.followed_up_at,
               r.latitude, r.longitude, r.gps_accuracy_m, r.gps_unavailable_reason,
               r.captured_at, r.verification_status, r.created_at, r.updated_at
        FROM public.referral r
        JOIN public.volunteer_registration vr ON vr.volunteer_id = r.volunteer_id
        JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = r.village_lgd_code
        JOIN public.referral_facility_master rfm
          ON rfm.referral_facility_id = r.referral_facility_id
         AND rfm.referral_stream = r.referral_stream
        WHERE r.referral_id = :referral_id
        """
    )
    row = db.execute(query, {"referral_id": referral_id}).mappings().one_or_none()

    # 3. Server-side existence check: 404 if not found
    if not row:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "REFERRAL_NOT_FOUND",
                "message": f"Referral record with ID {referral_id} was not found.",
            },
        )

    data = dict(row)

    # 4. Server-side authorization validation
    if volunteer_id is not None and data["volunteer_id"] != volunteer_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this referral.",
            },
        )

    if supervisor_id is not None and data["supervisor_id"] != supervisor_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You can only view referrals from your assigned volunteers.",
            },
        )

    # 5. Fetch associated attachments
    att_list = attachments.get_attachments_for_entity(
        db,
        "REFERRAL",
        referral_id
    )

    data["attachments"] = att_list

    data["photos"] = [
        a for a in att_list
        if a.get("file_kind") == "IMAGE"
    ]

    data["videos"] = [
        a for a in att_list
        if a.get("file_kind") == "VIDEO"
    ]

    data["documents"] = [
        a for a in att_list
        if a.get("file_kind") == "DOCUMENT"
    ]
    return data

def _add_referral_attachments(
    db: Session,
    volunteer_id: int | None,
    items: list[dict],
) -> None:
    if not items:
        return
    attachments.attach_to_items(db, "REFERRAL", items, "referral_id")


def validate_volunteer(
    db: Session,
    volunteer_id: int,
) -> None:
    """
    Assumes the volunteer table is public.volunteer_registration
    and its primary key is volunteer_id.

    Verify these identifiers against your actual schema.
    """

    statement = text("""
        SELECT 1
        FROM public.volunteer_registration
        WHERE volunteer_id = :volunteer_id
        LIMIT 1
    """)

    exists = db.execute(
        statement,
        {"volunteer_id": volunteer_id},
    ).scalar_one_or_none()

    if exists is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "code": "INVALID_VOLUNTEER",
                "message": "Selected volunteer does not exist.",
            },
        )


def validate_village(
    db: Session,
    village_lgd_code: int,
) -> None:
    """
    Assumes the village table is public.village_master
    and it contains village_lgd_code and is_active.

    Verify these identifiers against your actual schema.
    """

    statement = text("""
        SELECT 1
        FROM public.village_master
        WHERE village_lgd_code = :village_lgd_code
          AND is_active = TRUE
        LIMIT 1
    """)

    exists = db.execute(
        statement,
        {"village_lgd_code": village_lgd_code},
    ).scalar_one_or_none()

    if exists is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "code": "INVALID_VILLAGE",
                "message": "Selected village is invalid or inactive.",
            },
        )


def create_referral(
    db: Session,
    data: ReferralCreate,
) -> Referral:

    # 1. Validate facility ID, stream and active status.
    validate_facility(
        db=db,
        facility_id=data.referral_facility_id,
        stream=data.referral_stream,
    )

    # 2. Validate volunteer exists.
    if not data.volunteer_id:
        first_vol = db.execute(text("SELECT volunteer_id FROM public.volunteer_registration ORDER BY volunteer_id LIMIT 1")).scalar_one_or_none()
        if first_vol:
            data.volunteer_id = first_vol
        else:
            raise HTTPException(422, "No volunteer found in system.")

    validate_volunteer(
        db=db,
        volunteer_id=data.volunteer_id,
    )

    # 3. Validate village exists and is active.
    if not data.village_lgd_code:
        vol_village = db.execute(
            text("SELECT village_lgd_code FROM public.volunteer_registration WHERE volunteer_id = :id"),
            {"id": data.volunteer_id},
        ).scalar_one_or_none()
        if vol_village:
            data.village_lgd_code = vol_village
        else:
            first_active = db.execute(
                text("SELECT village_lgd_code FROM public.village_master WHERE is_active ORDER BY village_lgd_code LIMIT 1")
            ).scalar_one_or_none()
            if first_active:
                data.village_lgd_code = first_active
            else:
                raise HTTPException(422, "No active village found in system.")

    validate_village(
        db=db,
        village_lgd_code=data.village_lgd_code,
    )

    ready_files = attachments.read_all(
        {
            "photos": data.photos,
            "videos": data.videos,
            "documents": data.documents,
        }
    )

    # 4. Prepare validated payload.
    payload = data.model_dump()
    payload.pop("photos", None)
    payload.pop("videos", None)
    payload.pop("documents", None)

    # Force verification_status to 'SUBMITTED' - client cannot override
    payload["verification_status"] = "SUBMITTED"

    # 5. Use DB default for captured_at if not provided.
    if payload.get("captured_at") is None:
        payload.pop("captured_at", None)

    # 5b. Set followed_up_at if followed up and not specified
    if payload.get("is_followed_up"):
        if not payload.get("followed_up_at"):
            from datetime import datetime, timezone
            payload["followed_up_at"] = datetime.now(timezone.utc)
    else:
        payload.pop("followed_up_at", None)

    # 6. Create ORM object.
    referral = Referral(**payload)
    referral.verification_status = "SUBMITTED"

    try:
        db.add(referral)

        db.flush()
        db.refresh(referral)

        if ready_files:
            rows = attachments.save_files(
                "referrals",
                referral.referral_code,
                ready_files,
            )
            db.execute(
                text(
                    """
                    INSERT INTO public.attachment (
                        volunteer_id, entity_type, entity_id, file_kind,
                        file_name, storage_path, mime_type, size_bytes
                    ) VALUES (
                        :volunteer_id, 'REFERRAL', :entity_id, :file_kind,
                        :file_name, :storage_path, :mime_type, :size_bytes
                    )
                    """
                ),
                [
                    {
                        "volunteer_id": referral.volunteer_id,
                        "entity_id": referral.referral_id,
                        **row,
                    }
                    for row in rows
                ],
            )

        # Commit transaction.
        db.commit()

        # Refresh after commit.
        db.refresh(referral)
        referral_dict = {
            c.name: getattr(referral, c.name) for c in referral.__table__.columns
        }
        att_list = attachments.get_attachments_for_entity(
            db, "REFERRAL", referral.referral_id
        )
        referral_dict["attachments"] = att_list
        referral_dict["photos"] = [a for a in att_list if a.get("file_kind") == "IMAGE"]
        referral_dict["videos"] = [a for a in att_list if a.get("file_kind") == "VIDEO"]
        referral_dict["documents"] = [a for a in att_list if a.get("file_kind") == "DOCUMENT"]
        return referral_dict

    except IntegrityError as exc:
        db.rollback()
        attachments.delete_files("referrals", referral.referral_code)

        original_error = getattr(exc, "orig", None)
        diagnostic = getattr(original_error, "diag", None)

        logger.error(
            ("Referral IntegrityError | error=%s | " "constraint=%s | detail=%s"),
            str(original_error),
            getattr(diagnostic, "constraint_name", None),
            getattr(diagnostic, "message_detail", None),
            exc_info=True,
        )

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "code": "REFERRAL_CONSTRAINT_ERROR",
                "message": (
                    "Referral could not be saved because "
                    "one or more values violate a database constraint."
                ),
            },
        ) from exc

    except SQLAlchemyError as exc:
        db.rollback()
        attachments.delete_files("referrals", referral.referral_code)

        logger.exception("Unexpected database error while creating referral")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "code": "REFERRAL_SAVE_FAILED",
                "message": ("Referral could not be saved. Please try again."),
            },
        ) from exc
    except Exception:
        db.rollback()
        attachments.delete_files("referrals", referral.referral_code)
        raise


def update_referral(
    db: Session,
    referral_id: int,
    data: ReferralUpdate,
    actor: dict | None,
) -> dict:
    referral = db.execute(
        select(Referral).where(Referral.referral_id == referral_id)
    ).scalar_one_or_none()

    if not referral:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "REFERRAL_NOT_FOUND",
                "message": f"Referral record with ID {referral_id} was not found.",
            },
        )

    # Authority validation and workflow target status determination
    target_status = "EDITED"
    if actor:
        role = actor.get("role")
        if role == "COHV":
            v_id = actor.get("volunteer_id")
            if referral.volunteer_id != v_id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "You are not authorized to modify this referral.",
                    },
                )
            if referral.verification_status in ("VERIFIED", "CLOSED"):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "Verified or closed referrals cannot be modified by volunteers.",
                    },
                )
            # Volunteer cannot verify or close their own referral
            if data.verification_status in ("VERIFIED", "CLOSED"):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "Only a supervisor or administrator can mark a referral as verified or closed.",
                    },
                )
            # Editing an existing referral transitions verification_status to 'EDITED'
            target_status = "EDITED"
        elif role in ("SUPERVISOR", "ADMIN"):
            if role == "SUPERVISOR" and not check_supervisor_jurisdiction(
                db, actor["supervisor_id"], referral.volunteer_id
            ):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={
                        "code": "FORBIDDEN",
                        "message": "You can only modify referrals from your assigned volunteers.",
                    },
                )
            if data.verification_status is not None:
                target_status = data.verification_status
            else:
                target_status = "EDITED"
    else:
        target_status = "EDITED"

    # Data validation
    stream_str = data.referral_stream.value if hasattr(data.referral_stream, "value") else data.referral_stream
    target_stream = stream_str or referral.referral_stream
    target_facility_id = data.referral_facility_id or referral.referral_facility_id

    if data.referral_facility_id is not None or data.referral_stream is not None:
        validate_facility(db, facility_id=target_facility_id, stream=target_stream)
        referral.referral_stream = target_stream
        referral.referral_facility_id = target_facility_id

    target_event_date = data.event_date or referral.event_date
    target_referral_date = data.referral_date or referral.referral_date
    if target_referral_date < target_event_date:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "code": "INVALID_DATES",
                "message": "Referral date cannot be before event date.",
            },
        )
    if data.event_date is not None:
        referral.event_date = data.event_date
    if data.referral_date is not None:
        referral.referral_date = data.referral_date

    if data.village_lgd_code is not None:
        validate_village(db, data.village_lgd_code)
        referral.village_lgd_code = data.village_lgd_code

    if data.reason is not None:
        referral.reason = data.reason

    if "referral_institution_name" in data.model_fields_set:
        referral.referral_institution_name = data.referral_institution_name

    if "description" in data.model_fields_set:
        referral.description = data.description

    if data.is_followed_up is not None:
        referral.is_followed_up = data.is_followed_up
        if data.is_followed_up:
            referral.followed_up_at = data.followed_up_at or datetime.now(timezone.utc)
        else:
            referral.followed_up_at = None

    referral.verification_status = target_status
    referral.updated_at = datetime.now(timezone.utc)

    if data.latitude is not None:
        referral.latitude = data.latitude
    if data.longitude is not None:
        referral.longitude = data.longitude
    if data.gps_accuracy_m is not None:
        referral.gps_accuracy_m = data.gps_accuracy_m
    if data.gps_unavailable_reason is not None:
        referral.gps_unavailable_reason = data.gps_unavailable_reason

    attachments.sync_entity_attachments(
        db=db,
        volunteer_id=referral.volunteer_id,
        entity_type="REFERRAL",
        entity_id=referral.referral_id,
        entity_subdir="referrals",
        entity_code=referral.referral_code,
        files_by_field={
            "photos": data.photos,
            "videos": data.videos,
            "documents": data.documents,
        },
    )

    db.commit()
    db.refresh(referral)

    return get_referral_by_id(
        db=db,
        referral_id=referral.referral_id,
        volunteer_id=None,
        supervisor_id=None,
    )
