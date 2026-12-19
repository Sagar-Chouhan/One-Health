from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.master_module.labels import original_alert_category_id
from app.common import attachments


def volunteer_scope(db: Session, volunteer_id: int) -> dict[str, Any] | None:
    """The volunteer's COHV type and district - the form's Primary sector and
    village list both come from here."""
    row = db.execute(
        text(
            """
            SELECT department_name AS cohv_type, department_id, state_lgd_code, district_lgd_code
            FROM public.volunteer_registration
            WHERE volunteer_id = :id
            """
        ),
        {"id": volunteer_id},
    ).mappings().one_or_none()
    return dict(row) if row else None


def existing_by_client_ref(db: Session, volunteer_id: int, client_ref: str) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT event_report_id, event_report_code, verification_status
            FROM public.event_report
            WHERE volunteer_id = :volunteer_id AND client_ref = :client_ref
            """
        ),
        {"volunteer_id": volunteer_id, "client_ref": client_ref},
    ).mappings().one_or_none()
    return dict(row) if row else None


def list_event_reports(
    db: Session,
    volunteer_id: int,
    *,
    limit: int,
    offset: int,
) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT
                e.event_report_id, e.event_report_code, e.volunteer_id,
                e.client_ref, e.device_id, e.event_type_id, e.event_type_other,
                e.sector_code, e.event_date, e.event_time, e.village_lgd_code,
                e.is_out_of_area, e.purpose_of_visit, e.location_type, e.total_visits,
                e.population_type_id, e.population_other, e.subcategory_id, psm.subcategory_name,
                e.description, e.observations,
                e.action_taken, e.referral_generated, e.alert_generated,
                e.follow_up_required, e.latitude, e.longitude, e.gps_accuracy_m,
                e.gps_unavailable_reason, e.captured_at, e.verification_status,
                e.created_at
            FROM public.event_report e
            LEFT JOIN public.population_subcategory_master psm ON psm.subcategory_id = e.subcategory_id
            WHERE e.volunteer_id = :volunteer_id
            ORDER BY e.event_date DESC, e.event_time DESC, e.event_report_id DESC
            LIMIT :limit OFFSET :offset
            """
        ),
        {"volunteer_id": volunteer_id, "limit": limit, "offset": offset},
    ).mappings().all()

    reports = [dict(row) for row in rows]
    if not reports:
        return reports


    attachment_rows = db.execute(
        text(
            """
            SELECT attachment_id, entity_id, file_kind, file_name,
                   storage_path, mime_type, size_bytes, caption
            FROM public.attachment
            WHERE volunteer_id = :volunteer_id
              AND entity_type = 'EVENT_REPORT'
              AND entity_id = ANY(:event_ids)
            ORDER BY attachment_id
            """
        ),
        {
            "volunteer_id": volunteer_id,
            "event_ids": [row["event_report_id"] for row in reports],
        },
    ).mappings().all()

    attachments_by_report: dict[int, list[dict[str, Any]]] = {}
    for row in attachment_rows:
        attachment = dict(row)
        report_id = attachment.pop("entity_id")
        attachments_by_report.setdefault(report_id, []).append(attachment)

    for report in reports:
        report["attachments"] = attachments_by_report.get(
            report["event_report_id"], []
        )
    return reports


def list_event_reports_page(
    db: Session,
    *,
    owner_volunteer_id: int,
    filters: dict,
) -> tuple[list[dict[str, Any]], int]:
    conditions = ["e.volunteer_id = :owner_volunteer_id"]
    params = {
        "owner_volunteer_id": owner_volunteer_id,
        "limit": filters["page_size"],
        "offset": (filters["page"] - 1) * filters["page_size"],
    }
    for clause, key in (
        ("vh.state_lgd_code = :state_lgd_code", "state_lgd_code"),
        ("vh.district_lgd_code = :district_lgd_code", "district_lgd_code"),
        ("e.village_lgd_code = :village_lgd_code", "village_lgd_code"),
        ("e.verification_status = :verification_status", "verification_status"),
        ("e.event_date >= :from_date", "from_date"),
        ("e.event_date <= :to_date", "to_date"),
    ):
        if filters.get(key) is not None:
            conditions.append(clause)
            params[key] = filters[key]
    if filters.get("search"):
        conditions.append(
            "(e.event_report_code ILIKE :search "
            "OR vr.volunteer_name ILIKE :search "
            "OR vh.village_name ILIKE :search)"
        )
        params["search"] = f"%{filters['search']}%"
    if filters.get("volunteer_id") is not None:
        conditions.append("e.volunteer_id = :volunteer_id")
        params["volunteer_id"] = filters["volunteer_id"]

    where = " AND ".join(conditions)
    sort_column = {"event_date": "e.event_date", "created_at": "e.created_at"}[
        filters["sort_by"]
    ]
    direction = "ASC" if filters["sort_order"] == "asc" else "DESC"
    from_sql = """
        FROM public.event_report e
        JOIN public.volunteer_registration vr ON vr.volunteer_id = e.volunteer_id
        JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = e.village_lgd_code
    """
    total = db.execute(
        text(f"SELECT COUNT(*) {from_sql} WHERE {where}"),
        params,
    ).scalar_one()
    rows = db.execute(
        text(
            f"""
            SELECT e.event_report_id, e.event_report_code, e.volunteer_id,
                   vr.volunteer_name, e.village_lgd_code, vh.village_name,
                   vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
                   e.event_type_id, etm.event_type_name,
                   e.population_type_id, ptm.population_type_name,
                   e.subcategory_id, psm.subcategory_name,
                   e.event_date, e.verification_status, e.created_at
            {from_sql}
            JOIN public.event_type_master etm ON etm.event_type_id = e.event_type_id
            LEFT JOIN public.population_type_master ptm ON ptm.population_type_id = e.population_type_id
            LEFT JOIN public.population_subcategory_master psm ON psm.subcategory_id = e.subcategory_id
            WHERE {where}
            ORDER BY {sort_column} {direction}, e.event_report_id DESC
            LIMIT :limit OFFSET :offset
            """
        ),
        params,
    ).mappings().all()
    items = [dict(row) for row in rows]
    attachments.attach_to_items(db, "EVENT_REPORT", items, "event_report_id")
    return items, int(total)


def insert_event(db: Session, params: dict) -> dict[str, Any]:
    return db.execute(
        text(
            """
            INSERT INTO public.event_report (
                volunteer_id, client_ref, device_id,
                event_type_id, event_type_other, sector_code,
                event_date, event_time, village_lgd_code, is_out_of_area,
                purpose_of_visit, location_type, total_visits,
                population_type_id, population_other, subcategory_id,
                description, observations, action_taken,
                referral_generated, alert_generated, follow_up_required,
                latitude, longitude, gps_accuracy_m, gps_unavailable_reason
            ) VALUES (
                :volunteer_id, :client_ref, :device_id,
                :event_type_id, :event_type_other, :sector_code,
                :event_date, :event_time, :village_lgd_code, :is_out_of_area,
                :purpose_of_visit, :location_type, :total_visits,
                :population_type_id, :population_other, :subcategory_id,
                :description, :observations, :action_taken,
                :referral_generated, :alert_generated, :follow_up_required,
                :latitude, :longitude, :gps_accuracy_m, :gps_unavailable_reason
            )
            RETURNING event_report_id, event_report_code, verification_status, subcategory_id
            """
        ),
        params,
    ).mappings().one()


def insert_attachments(db: Session, volunteer_id: int, event_report_id: int, rows: list[dict]) -> None:
    for r in rows:
        db.execute(
            text(
                """
                INSERT INTO public.attachment (
                    volunteer_id, entity_type, entity_id, file_kind,
                    file_name, storage_path, mime_type, size_bytes
                ) VALUES (
                    :volunteer_id, 'EVENT_REPORT', :entity_id, :file_kind,
                    :file_name, :storage_path, :mime_type, :size_bytes
                )
                """
            ),
            {"volunteer_id": volunteer_id, "entity_id": event_report_id, **r},
        )


def alert_category_id(db: Session, name: str) -> int | None:
    original_id = original_alert_category_id(db, name)
    if original_id is not None:
        return original_id
    return db.execute(
        text("SELECT alert_category_id FROM public.alert_category_master WHERE alert_category_name = :name AND is_active"),
        {"name": name},
    ).scalar_one_or_none()


def insert_alert(db: Session, params: dict) -> str:
    return db.execute(
        text(
            """
            INSERT INTO public.alert (
                volunteer_id, device_id, alert_category_id, event_report_id,
                event_category, alert_date, village_lgd_code,
                description, action_taken, is_auto_generated, current_stage,
                closure_status, latitude, longitude, gps_accuracy_m, gps_unavailable_reason
            ) VALUES (
                :volunteer_id, :device_id, :alert_category_id, :event_report_id,
                :event_category, :alert_date, :village_lgd_code,
                :description, :action_taken, FALSE, 'SUPERVISOR',
                'OPEN', :latitude, :longitude, :gps_accuracy_m, :gps_unavailable_reason
            )
            RETURNING alert_code
            """
        ),
        params,
    ).scalar_one()


def notify(db: Session, volunteer_id: int, title: str, detail: str) -> None:
    db.execute(
        text(
            """
            INSERT INTO public.notification (volunteer_id, title, detail)
            VALUES (:volunteer_id, :title, :detail)
            """
        ),
        {"volunteer_id": volunteer_id, "title": title, "detail": detail},
    )


def list_all(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict[str, Any]]:
    """Return event reports within the requested volunteer and supervisor scope."""
    rows = db.execute(
        text(
            """
            SELECT
                e.event_report_id,
                e.event_report_code,
                e.volunteer_id,
                vr.volunteer_name,
                e.village_lgd_code,
                vh.village_name,
                vh.state_lgd_code,
                vh.district_lgd_code,
                vh.block_lgd_code,
                e.event_type_id,
                etm.event_type_name,
                e.population_type_id,
                ptm.population_type_name,
                e.subcategory_id,
                psm.subcategory_name,
                e.sector_code,
                e.event_date,
                e.event_time,
                e.is_out_of_area,
                e.purpose_of_visit,
                e.location_type,
                e.total_visits,
                e.description,
                e.observations,
                e.action_taken,
                e.referral_generated,
                e.alert_generated,
                e.follow_up_required,
                e.latitude,
                e.longitude,
                e.gps_accuracy_m,
                e.gps_unavailable_reason,
                e.captured_at,
                e.verification_status,
                e.created_at
            FROM public.event_report AS e
            JOIN public.volunteer_registration AS vr
                ON vr.volunteer_id = e.volunteer_id
            LEFT JOIN public.v_village_hierarchy AS vh
                ON vh.village_lgd_code = e.village_lgd_code
            LEFT JOIN public.event_type_master AS etm
                ON etm.event_type_id = e.event_type_id
            LEFT JOIN public.population_type_master AS ptm
                ON ptm.population_type_id = e.population_type_id
            LEFT JOIN public.population_subcategory_master AS psm
                ON psm.subcategory_id = e.subcategory_id
            WHERE (CAST(:volunteer_id AS BIGINT) IS NULL OR e.volunteer_id = :volunteer_id)
              AND (CAST(:supervisor_id AS INTEGER) IS NULL OR vr.supervisor_id = :supervisor_id)
            ORDER BY
                e.event_date DESC NULLS LAST,
                e.event_time DESC NULLS LAST,
                e.event_report_id DESC
            """
        ),
        {"volunteer_id": volunteer_id, "supervisor_id": supervisor_id},
    ).mappings().all()

    reports = [dict(row) for row in rows]
    if reports:
        attachments.attach_to_items(
            db,
            "EVENT_REPORT",
            reports,
            "event_report_id",
        )
    return reports


def get_by_id(db: Session, event_report_id: int) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT
                e.event_report_id, e.event_report_code, e.volunteer_id,
                vr.volunteer_name, vr.supervisor_id,
                e.village_lgd_code, vh.village_name,
                vh.gram_panchayat_name, vh.block_name, vh.district_name, vh.state_name,
                vh.state_lgd_code, vh.district_lgd_code, vh.block_lgd_code,
                e.client_ref, e.device_id,
                e.event_type_id, etm.event_type_name, e.event_type_other,
                e.population_type_id, ptm.population_type_name, e.population_other,
                e.subcategory_id, psm.subcategory_name,
                e.sector_code, e.event_date, e.event_time,
                e.is_out_of_area, e.purpose_of_visit, e.location_type, e.total_visits,
                e.description, e.observations, e.action_taken,
                e.referral_generated, e.alert_generated, e.follow_up_required,
                e.latitude, e.longitude, e.gps_accuracy_m, e.gps_unavailable_reason,
                e.captured_at, e.verification_status, e.created_at, e.updated_at
            FROM public.event_report e
            JOIN public.volunteer_registration vr ON vr.volunteer_id = e.volunteer_id
            JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = e.village_lgd_code
            JOIN public.event_type_master etm ON etm.event_type_id = e.event_type_id
            LEFT JOIN public.population_type_master ptm ON ptm.population_type_id = e.population_type_id
            LEFT JOIN public.population_subcategory_master psm ON psm.subcategory_id = e.subcategory_id
            WHERE e.event_report_id = :event_report_id
            """
        ),
        {"event_report_id": event_report_id},
    ).mappings().one_or_none()
    if not row:
        return None
    data = dict(row)
    data["attachments"] = attachments.get_attachments_for_entity(db, "EVENT_REPORT", event_report_id)
    return data


def update_event(db: Session, event_report_id: int, values: dict[str, Any]) -> None:
    set_clauses = []
    params: dict[str, Any] = {"event_report_id": event_report_id}
    for key, val in values.items():
        set_clauses.append(f"{key} = :{key}")
        params[key] = val
    if set_clauses:
        sql = f"""
            UPDATE public.event_report
            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
            WHERE event_report_id = :event_report_id
        """
        db.execute(text(sql), params)
