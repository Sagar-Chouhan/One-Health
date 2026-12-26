import logging
from math import ceil
from typing import Any

from fastapi import BackgroundTasks, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.master_module.lookups import events as master_repository

from app.master_module.labels import reporting_sector
from app.common import alert_mailer, attachments
from app.cohv_module.events import repository
from app.cohv_module.events.schemas import (
    ALERT_CATEGORY_OF_SECTOR,
    BACK_ENTRY_DAYS,
    DEFAULT_ALERT_CATEGORY,
    EventReportForm,
    EventReportUpdate,
    LOCATION_TYPES,
)
from app.common.authorization import authorize_record_update, check_supervisor_jurisdiction

logger = logging.getLogger(__name__)

def _invalid(detail: str) -> HTTPException:
    return HTTPException(status_code=422, detail=detail)


def sector_for_volunteer(db: Session, volunteer_id: int) -> tuple[dict, str]:
    scope = repository.volunteer_scope(db, volunteer_id)
    if scope is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Volunteer not found.")
    sector_code = reporting_sector(db, scope.get("department_id"), scope["cohv_type"])
    if sector_code is None:
        raise _invalid("Your COHV type has no reporting sector.")
    return scope, sector_code


def get_form_metadata(db: Session, volunteer_id: int) -> dict:
    """Everything the Event Reporting form needs for this volunteer: the
    locked Primary sector, its Event and Population lists, their district's
    villages, and the attachment limits."""
    from datetime import date, timedelta

    scope, sector_code = sector_for_volunteer(db, volunteer_id)
    sec = master_repository.sector(db, sector_code)
    if sec is None:
        logger.warning(
            "Reporting sector %r is missing from sector_master for volunteer %s. Using default metadata.",
            sector_code,
            volunteer_id,
        )
        sec = {
            "sector_code": sector_code,
            "sector_name": "Public Health" if sector_code in ("human", "public") else sector_code.capitalize(),
            "population_label": "Human Population" if sector_code in ("human", "public") else "Population Exposed",
        }
    today = date.today()

    return {
        "primary_sector": {"sector_code": sec["sector_code"], "sector_name": sec["sector_name"]},
        "event_types": master_repository.event_types_for(db, sector_code),
        "population": {
            "label": sec["population_label"],
            "options": master_repository.population_types_for(db, sector_code),
        },
        "location_types": list(LOCATION_TYPES),
        "villages": master_repository.villages_in_district(db, scope["district_lgd_code"]),
        "upload_limits": attachments.upload_limits(),
        "min_date": today - timedelta(days=BACK_ENTRY_DAYS),
        "max_date": today,
    }


def list_event_reports(
    db: Session,
    volunteer_id: int,
    *,
    limit: int,
    offset: int,
) -> list[dict]:
    return repository.list_event_reports(
        db,
        volunteer_id,
        limit=limit,
        offset=offset,
    )


def list_event_reports_page(db: Session, volunteer_id: int, query) -> dict:
    filters = query.model_dump()
    if filters["volunteer_id"] not in (None, volunteer_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only list your own event reports.",
        )
    items, total = repository.list_event_reports_page(
        db,
        owner_volunteer_id=volunteer_id,
        filters=filters,
    )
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


def _validate(db: Session, data: EventReportForm, scope: dict, sector_code: str) -> None:
    event_type = master_repository.event_type_in_sector(db, data.event_type_id, sector_code)
    if event_type is None:
        raise _invalid("Selected event is not valid for your sector.")
    if event_type["is_other"] and not data.event_type_other:
        raise _invalid("Event (please specify) cannot be left blank.")

    population = master_repository.population_in_sector(db, data.population_type_id, sector_code)
    if population is None:
        raise _invalid("Selected population is not valid for your sector.")
    if population["is_other"] and not data.population_other:
        raise _invalid("Population (please specify) cannot be left blank.")

    if data.subcategory_id is not None and not master_repository.subcategory_in_population_type(
        db, data.subcategory_id, data.population_type_id
    ):
        raise _invalid("Selected population subcategory does not belong to the population type.")

    village_district = master_repository.village_district(db, data.village_lgd_code)
    if village_district is None:
        raise _invalid("Selected village / ward is invalid or inactive.")
    if village_district != scope["district_lgd_code"] and not data.is_out_of_area:
        raise _invalid(
            "This village is outside your registered area. Tick "
            '"Authorised out-of-area visit" to record it.'
        )

    # An alert needs something to act on; the alert table requires both fields.
    if data.alert_generated and not data.action_taken:
        raise _invalid('Immediate action taken is required when "Alert generated" is ticked.')


def create_event_report(
    db: Session,
    volunteer_id: int,
    data: EventReportForm,
    *,
    background_tasks: BackgroundTasks | None = None,
) -> dict:
    """Validate and store an event report, its attachments, and - when the
    volunteer ticked Alert generated - the linked alert. All in one
    transaction: if the files cannot be written, nothing is committed."""
    scope, sector_code = sector_for_volunteer(db, volunteer_id)

    # Offline re-send of a record already stored: return it, don't duplicate.
    if data.client_ref:
        existing = repository.existing_by_client_ref(db, volunteer_id, data.client_ref)
        if existing:
            return {
                "message": "Event report already submitted.",
                "event_report_id": existing["event_report_id"],
                "event_report_code": existing["event_report_code"],
                "verification_status": existing["verification_status"],
                "duplicate": True,
            }

    _validate(db, data, scope, sector_code)
    ready_files = attachments.read_all(
        {"photos": data.photos, "videos": data.videos, "documents": data.documents}
    )

    gps = {
        "latitude": data.latitude,
        "longitude": data.longitude,
        "gps_accuracy_m": data.gps_accuracy_m,
        "gps_unavailable_reason": data.gps_unavailable_reason,
    }

    saved = False
    event = None
    try:
        event = repository.insert_event(
            db,
            {
                "volunteer_id": volunteer_id,
                "client_ref": data.client_ref,
                "device_id": data.device_id,
                "event_type_id": data.event_type_id,
                "event_type_other": data.event_type_other,
                "sector_code": sector_code,
                "event_date": data.date,
                "event_time": data.time,
                "village_lgd_code": data.village_lgd_code,
                "is_out_of_area": data.is_out_of_area,
                "purpose_of_visit": data.purpose_of_visit,
                "location_type": data.location_type.upper(),
                "total_visits": data.total_visits,
                "population_type_id": data.population_type_id,
                "population_other": data.population_other,
                "subcategory_id": data.subcategory_id,
                "description": data.description,
                "observations": data.observations,
                "action_taken": data.action_taken,
                "referral_generated": data.referral_generated,
                "alert_generated": data.alert_generated,
                "follow_up_required": data.follow_up_required,
                **gps,
            },
        )

        if ready_files:
            rows = attachments.save_all(event["event_report_code"], ready_files)
            saved = True
            repository.insert_attachments(db, volunteer_id, event["event_report_id"], rows)

        alert_code = None
        if data.alert_generated:
            category = ALERT_CATEGORY_OF_SECTOR.get(sector_code, DEFAULT_ALERT_CATEGORY)
            alert_code = repository.insert_alert(
                db,
                {
                    "volunteer_id": volunteer_id,
                    "device_id": data.device_id,
                    "alert_category_id": repository.alert_category_id(db, category),
                    "event_report_id": event["event_report_id"],
                    "event_category": data.event_type_other or None,
                    "alert_date": data.date,
                    "village_lgd_code": data.village_lgd_code,
                    "description": data.description or data.observations or category,
                    "action_taken": data.action_taken,
                    **gps,
                },
            )
            repository.notify(
                db,
                volunteer_id,
                "Alert raised",
                f"Event {event['event_report_code']} generated alert {alert_code}, "
                "sent to your supervisor for escalation.",
            )

        db.commit()

        if alert_code and background_tasks is not None:
            try:
                payloads = alert_mailer.prepare_new_alert_email(db, alert_code=alert_code)
                if payloads:
                    background_tasks.add_task(alert_mailer.dispatch_alert_emails, payloads)
            except Exception as mail_exc:  # noqa: BLE001 - never fail committed alert
                logger.warning("Failed to prepare new-alert email for %s: %s", alert_code, mail_exc)

    except OSError as exc:
        db.rollback()
        if saved and event:
            attachments.delete_saved(event["event_report_code"])
        logger.error("Event attachment could not be saved: %s", exc)
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "Attachments could not be saved. Please try again.",
        ) from exc

    except IntegrityError as exc:
        db.rollback()
        if saved and event:
            attachments.delete_saved(event["event_report_code"])
        constraint = getattr(getattr(exc.orig, "diag", None), "constraint_name", "") or ""
        logger.warning("Event report constraint failure: %s", constraint)
        if constraint == "uq_event_report_client_ref":
            raise HTTPException(status.HTTP_409_CONFLICT, "This event report was already submitted.") from exc
        raise _invalid("One or more selected values are invalid.") from exc

    except SQLAlchemyError as exc:
        db.rollback()
        if saved and event:
            attachments.delete_saved(event["event_report_code"])
        logger.error("Event report database operation failed: %s", type(exc).__name__)
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "Event report could not be submitted. Please try again.",
        ) from exc

    att_list = attachments.get_attachments_for_entity(db, "EVENT_REPORT", event["event_report_id"])
    return {
        "message": "Event report submitted. Awaiting verification.",
        "event_report_id": event["event_report_id"],
        "event_report_code": event["event_report_code"],
        "verification_status": event["verification_status"],
        "alert_code": alert_code,
        "subcategory_id": event.get("subcategory_id", data.subcategory_id),
        "attachments": att_list,
        "photos": [a for a in att_list if a.get("file_kind") == "IMAGE"],
        "videos": [a for a in att_list if a.get("file_kind") == "VIDEO"],
        "documents": [a for a in att_list if a.get("file_kind") == "DOCUMENT"],
        "duplicate": False,
    }


def list_all_event_reports(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict[str, Any]]:
    return repository.list_all(db, volunteer_id, supervisor_id=supervisor_id)


def get_event_report_by_id(
    db: Session,
    event_report_id: int,
    volunteer_id: int | None = None,
    supervisor_id: int | None = None,
) -> dict[str, Any]:
    if event_report_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="event_report_id must be a positive integer greater than zero.",
        )

    record = repository.get_by_id(db, event_report_id)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "EVENT_REPORT_NOT_FOUND",
                "message": f"Event report record with ID {event_report_id} was not found.",
            },
        )

    if (volunteer_id is not None and record["volunteer_id"] != volunteer_id) or (
        supervisor_id is not None and not check_supervisor_jurisdiction(db, supervisor_id, record["volunteer_id"])
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "FORBIDDEN",
                "message": "You are not authorized to view this event report.",
            },
        )

    return record


def update_event_report(
    db: Session,
    event_report_id: int,
    data: EventReportUpdate,
    actor: dict,
    *,
    background_tasks: BackgroundTasks | None = None,
) -> dict[str, Any]:
    if event_report_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="event_report_id must be a positive integer greater than zero.",
        )

    record = repository.get_by_id(db, event_report_id)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "EVENT_REPORT_NOT_FOUND",
                "message": f"Event report record with ID {event_report_id} was not found.",
            },
        )

    authorize_record_update(
        db=db,
        actor=actor,
        record_volunteer_id=record["volunteer_id"],
        current_status=record["verification_status"],
        requested_status=data.verification_status,
        entity_name="event report",
    )

    update_fields: dict[str, Any] = {}

    if data.event_type_id is not None:
        valid_type = db.execute(
            text("SELECT 1 FROM public.event_type_master WHERE event_type_id = :id AND is_active"),
            {"id": data.event_type_id},
        ).scalar_one_or_none()
        if not valid_type:
            raise _invalid("Selected event type is invalid or inactive.")
        update_fields["event_type_id"] = data.event_type_id

    if data.event_type_other is not None:
        update_fields["event_type_other"] = data.event_type_other

    event_date = data.date or data.event_date
    if event_date is not None:
        update_fields["event_date"] = event_date

    event_time = data.time or data.event_time
    if event_time is not None:
        update_fields["event_time"] = event_time

    if data.village_lgd_code is not None:
        district = master_repository.village_district(db, data.village_lgd_code)
        if district is None:
            raise _invalid("Selected village / ward is invalid or inactive.")
        update_fields["village_lgd_code"] = data.village_lgd_code

    if data.is_out_of_area is not None:
        update_fields["is_out_of_area"] = data.is_out_of_area

    if data.purpose_of_visit is not None:
        update_fields["purpose_of_visit"] = data.purpose_of_visit

    if data.location_type is not None:
        update_fields["location_type"] = data.location_type.upper()

    if data.total_visits is not None:
        update_fields["total_visits"] = data.total_visits

    target_pop_id = data.population_type_id or record["population_type_id"]
    if data.population_type_id is not None:
        pop_type = master_repository.get_population_type_by_id(db, data.population_type_id)
        if not pop_type:
            raise _invalid("Selected population type is invalid or inactive.")
        update_fields["population_type_id"] = data.population_type_id

    if data.population_other is not None:
        update_fields["population_other"] = data.population_other

    target_sub_id = data.subcategory_id or data.population_subcategory_id
    if target_sub_id is not None:
        sub = master_repository.subcategory_in_population_type(db, target_sub_id, target_pop_id)
        if not sub:
            raise _invalid("Selected population subcategory does not belong to the population type.")
        update_fields["subcategory_id"] = target_sub_id

    if data.observations is not None:
        update_fields["observations"] = data.observations

    if data.action_taken is not None:
        update_fields["action_taken"] = data.action_taken

    if data.description is not None:
        update_fields["description"] = data.description

    if data.referral_generated is not None:
        update_fields["referral_generated"] = data.referral_generated

    if data.alert_generated is not None:
        update_fields["alert_generated"] = data.alert_generated

    if data.follow_up_required is not None:
        update_fields["follow_up_required"] = data.follow_up_required

    if data.latitude is not None:
        update_fields["latitude"] = data.latitude
    if data.longitude is not None:
        update_fields["longitude"] = data.longitude
    if data.gps_accuracy_m is not None:
        update_fields["gps_accuracy_m"] = data.gps_accuracy_m
    if data.gps_unavailable_reason is not None:
        update_fields["gps_unavailable_reason"] = data.gps_unavailable_reason

    if data.verification_status is not None:
        update_fields["verification_status"] = data.verification_status

    attachments.sync_entity_attachments(
        db=db,
        volunteer_id=record["volunteer_id"],
        entity_type="EVENT_REPORT",
        entity_id=event_report_id,
        entity_subdir="events",
        entity_code=record["event_report_code"],
        files_by_field={
            "photos": data.photos,
            "videos": data.videos,
            "documents": data.documents,
        },
    )

    created_alert_code = None
    if data.alert_generated:
        existing_alert = db.execute(
            text("SELECT 1 FROM public.alert WHERE event_report_id = :id"),
            {"id": event_report_id},
        ).scalar_one_or_none()
        if not existing_alert:
            category = ALERT_CATEGORY_OF_SECTOR.get(record["sector_code"], DEFAULT_ALERT_CATEGORY)
            created_alert_code = repository.insert_alert(
                db,
                {
                    "volunteer_id": record["volunteer_id"],
                    "device_id": record.get("device_id"),
                    "alert_category_id": repository.alert_category_id(db, category),
                    "event_report_id": event_report_id,
                    "event_category": data.event_type_other or record.get("event_type_other"),
                    "alert_date": event_date or record["event_date"],
                    "village_lgd_code": data.village_lgd_code or record["village_lgd_code"],
                    "description": data.observations or data.description or record.get("observations") or "Alert raised from updated event report",
                    "action_taken": data.action_taken or record.get("action_taken") or "Immediate action noted in event report",
                    "latitude": data.latitude if data.latitude is not None else record.get("latitude"),
                    "longitude": data.longitude if data.longitude is not None else record.get("longitude"),
                    "gps_accuracy_m": data.gps_accuracy_m if data.gps_accuracy_m is not None else record.get("gps_accuracy_m"),
                    "gps_unavailable_reason": data.gps_unavailable_reason if data.gps_unavailable_reason is not None else record.get("gps_unavailable_reason"),
                },
            )

    if update_fields:
        repository.update_event(db, event_report_id, update_fields)

    db.commit()
    if created_alert_code and background_tasks is not None:
        try:
            payloads = alert_mailer.prepare_new_alert_email(db, alert_code=created_alert_code)
            if payloads:
                background_tasks.add_task(alert_mailer.dispatch_alert_emails, payloads)
        except Exception as mail_exc:  # noqa: BLE001 - never fail committed alert
            logger.warning("Failed to prepare new-alert email for %s: %s", created_alert_code, mail_exc)
    return repository.get_by_id(db, event_report_id)
