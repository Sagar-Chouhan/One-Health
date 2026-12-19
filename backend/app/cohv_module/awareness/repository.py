from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.common import attachments


def active_village(db: Session, village_id: int) -> bool:
    return db.execute(text("""
        SELECT 1 FROM public.village_master
        WHERE village_lgd_code = :id AND is_active
    """), {"id": village_id}).scalar_one_or_none() is not None


def existing_by_client_ref(db: Session, volunteer_id: int, client_ref: str) -> dict[str, Any] | None:
    row = db.execute(text("""
        SELECT awareness_id, awareness_code, verification_status
        FROM public.awareness_activity
        WHERE volunteer_id = :volunteer_id AND client_ref = :client_ref
    """), {"volunteer_id": volunteer_id, "client_ref": client_ref}).mappings().one_or_none()
    return dict(row) if row else None


def insert(db: Session, volunteer_id: int, values: dict[str, Any]) -> dict[str, Any]:
    params = {
        "client_ref": None,
        "device_id": None,
        "people_reached": None,
        "awareness_topic_id": [],
        "topic_other": None,
        "department_id": None,
        "department_other": None,
        "description": None,
        "latitude": None,
        "longitude": None,
        "gps_accuracy_m": None,
        "gps_unavailable_reason": None,
        **values,
    }
    if params.get("awareness_topic_id") is None:
        params["awareness_topic_id"] = []
    if params.get("department_id") is not None and not params["department_id"]:
        params["department_id"] = []

    return dict(db.execute(text("""
        INSERT INTO public.awareness_activity (
            volunteer_id, client_ref, device_id, awareness_activity_id,
            activity_date, village_lgd_code, people_reached, awareness_topic_id,
            topic_other, department_id, department_other, description, latitude, longitude,
            gps_accuracy_m, gps_unavailable_reason
        ) VALUES (
            :volunteer_id, :client_ref, :device_id, :awareness_activity_id,
            :activity_date, :village_lgd_code, :people_reached, :awareness_topic_id,
            :topic_other, :department_id, :department_other, :description, :latitude, :longitude,
            :gps_accuracy_m, :gps_unavailable_reason
        )
        RETURNING awareness_id, awareness_code, verification_status
    """), {"volunteer_id": volunteer_id, **params}).mappings().one())


def insert_attachments(
    db: Session,
    volunteer_id: int,
    awareness_id: int,
    rows: list[dict[str, Any]],
) -> None:
    for row in rows:
        db.execute(
            text(
                """
                INSERT INTO public.attachment (
                    volunteer_id, entity_type, entity_id, file_kind,
                    file_name, storage_path, mime_type, size_bytes
                ) VALUES (
                    :volunteer_id, 'AWARENESS_ACTIVITY', :entity_id, :file_kind,
                    :file_name, :storage_path, :mime_type, :size_bytes
                )
                """
            ),
            {
                "volunteer_id": volunteer_id,
                "entity_id": awareness_id,
                **row,
            },
        )


def list_page(db: Session, volunteer_id: int, filters: dict[str, Any]) -> tuple[list[dict[str, Any]], int]:
    conditions = ["a.volunteer_id = :volunteer_id"]
    params: dict[str, Any] = {
        "volunteer_id": volunteer_id,
        "limit": filters["page_size"],
        "offset": (filters["page"] - 1) * filters["page_size"],
    }
    for clause, key in (
        ("a.awareness_activity_id = :awareness_activity_id", "awareness_activity_id"),
        ("a.village_lgd_code = :village_lgd_code", "village_lgd_code"),
        (":department_id = ANY(a.department_id)", "department_id"),
        ("a.verification_status = :verification_status", "verification_status"),
        ("a.activity_date >= :from_date", "from_date"),
        ("a.activity_date <= :to_date", "to_date"),
    ):
        if filters.get(key) is not None:
            conditions.append(clause)
            params[key] = filters[key]
    if filters.get("search"):
        conditions.append("""
            (a.awareness_code ILIKE :search OR vr.volunteer_name ILIKE :search
             OR aam.awareness_activity_name ILIKE :search
             OR vh.village_name ILIKE :search)
        """)
        params["search"] = f"%{filters['search']}%"
    where = " AND ".join(conditions)
    sort_column = {"activity_date": "a.activity_date", "created_at": "a.created_at"}[filters["sort_by"]]
    direction = "ASC" if filters["sort_order"] == "asc" else "DESC"
    joins = """
        FROM public.awareness_activity a
        JOIN public.volunteer_registration vr ON vr.volunteer_id = a.volunteer_id
        JOIN public.awareness_activity_master aam ON aam.awareness_activity_id = a.awareness_activity_id
        JOIN public.v_village_hierarchy vh ON vh.village_lgd_code = a.village_lgd_code
    """
    total = db.execute(text(f"SELECT COUNT(*) {joins} WHERE {where}"), params).scalar_one()
    rows = db.execute(text(f"""
        SELECT a.awareness_id, a.awareness_code, a.volunteer_id, vr.volunteer_name,
               a.awareness_activity_id, aam.awareness_activity_name, a.activity_date,
               a.village_lgd_code, vh.village_name, a.people_reached,
               COALESCE(a.awareness_topic_id, '{{}}') AS awareness_topic_id,
               ARRAY(
                   SELECT atm.awareness_topic_name
                   FROM public.awareness_topic_master atm
                   WHERE atm.awareness_topic_id = ANY(a.awareness_topic_id)
                   ORDER BY atm.awareness_topic_id
               ) AS awareness_topic_name,
               a.topic_other,
               COALESCE(a.department_id, '{{}}') AS department_id,
               ARRAY(
                   SELECT dm.department_name
                   FROM public.department_master dm
                   WHERE dm.department_id = ANY(a.department_id)
                   ORDER BY dm.department_id
               ) AS department_name,
               a.department_other,
               a.description,
               a.latitude, a.longitude, a.gps_accuracy_m, a.gps_unavailable_reason,
               a.verification_status, a.captured_at, a.created_at
        {joins}
        WHERE {where}
        ORDER BY {sort_column} {direction}, a.awareness_id DESC
        LIMIT :limit OFFSET :offset
    """), params).mappings().all()
    items = [dict(row) for row in rows]
    attachments.attach_to_items(db, "AWARENESS_ACTIVITY", items, "awareness_id")
    return items, int(total)


def list_all(
    db: Session, volunteer_id: int | None = None, *, supervisor_id: int | None = None
) -> list[dict[str, Any]]:
    where_sql = "WHERE a.volunteer_id = :volunteer_id" if volunteer_id is not None else "WHERE 1=1"
    params: dict[str, Any] = {}
    if volunteer_id is not None:
        params["volunteer_id"] = volunteer_id
    if supervisor_id is not None:
        where_sql += " AND vr.supervisor_id = :supervisor_id"
        params["supervisor_id"] = supervisor_id

    rows = db.execute(
        text(
            f"""
            SELECT a.awareness_id, a.awareness_code, a.volunteer_id,
                   vr.volunteer_name, a.awareness_activity_id,
                   aam.awareness_activity_name, a.activity_date,
                   a.village_lgd_code, vh.village_name, a.people_reached,
                   COALESCE(a.awareness_topic_id, '{{}}') AS awareness_topic_id,
                   ARRAY(
                       SELECT atm.awareness_topic_name
                       FROM public.awareness_topic_master atm
                       WHERE atm.awareness_topic_id = ANY(a.awareness_topic_id)
                       ORDER BY atm.awareness_topic_id
                   ) AS awareness_topic_name,
                   a.topic_other,
                   COALESCE(a.department_id, '{{}}') AS department_id,
                   ARRAY(
                       SELECT dm.department_name
                       FROM public.department_master dm
                       WHERE dm.department_id = ANY(a.department_id)
                       ORDER BY dm.department_id
                   ) AS department_name,
                   a.department_other,
                   a.description,
                   a.latitude, a.longitude, a.gps_accuracy_m, a.gps_unavailable_reason,
                   a.verification_status, a.captured_at, a.created_at
            FROM public.awareness_activity a
            JOIN public.volunteer_registration vr
              ON vr.volunteer_id = a.volunteer_id
            JOIN public.awareness_activity_master aam
              ON aam.awareness_activity_id = a.awareness_activity_id
            JOIN public.v_village_hierarchy vh
              ON vh.village_lgd_code = a.village_lgd_code
            {where_sql}
            ORDER BY a.activity_date DESC, a.awareness_id DESC
            """
        ),
        params,
    ).mappings().all()
    items = [dict(row) for row in rows]
    add_attachments(db, volunteer_id, items)
    return items


def add_attachments(db: Session, volunteer_id: int | None, items: list[dict]) -> None:
    if not items:
        return
    attachments.attach_to_items(db, "AWARENESS_ACTIVITY", items, "awareness_id")


def get_by_id(db: Session, awareness_id: int) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT
                a.awareness_id,
                a.awareness_code,
                a.volunteer_id,
                vr.volunteer_name,
                a.awareness_activity_id,
                aam.awareness_activity_name,
                a.activity_date,
                a.village_lgd_code,
                vh.village_name,
                a.people_reached,
                COALESCE(a.awareness_topic_id, '{}') AS awareness_topic_id,
                ARRAY(
                    SELECT atm.awareness_topic_name
                    FROM public.awareness_topic_master atm
                    WHERE atm.awareness_topic_id = ANY(a.awareness_topic_id)
                    ORDER BY atm.awareness_topic_id
                ) AS awareness_topic_name,
                a.topic_other,
                COALESCE(a.department_id, '{}') AS department_id,
                ARRAY(
                    SELECT dm.department_name
                    FROM public.department_master dm
                    WHERE dm.department_id = ANY(a.department_id)
                    ORDER BY dm.department_id
                ) AS department_name,
                a.department_other,
                a.description,
                a.latitude,
                a.longitude,
                a.gps_accuracy_m,
                a.gps_unavailable_reason,
                a.verification_status,
                a.captured_at,
                a.created_at
            FROM public.awareness_activity a
            JOIN public.volunteer_registration vr
              ON vr.volunteer_id = a.volunteer_id
            JOIN public.awareness_activity_master aam
              ON aam.awareness_activity_id = a.awareness_activity_id
            JOIN public.v_village_hierarchy vh
              ON vh.village_lgd_code = a.village_lgd_code
            WHERE a.awareness_id = :awareness_id
            """
        ),
        {"awareness_id": awareness_id},
    ).mappings().one_or_none()
    if not row:
        return None
    item = dict(row)
    add_attachments(db, item["volunteer_id"], [item])
    return item


ALLOWED_UPDATE_COLUMNS = {
    "awareness_activity_id",
    "activity_date",
    "village_lgd_code",
    "people_reached",
    "awareness_topic_id",
    "topic_other",
    "department_id",
    "department_other",
    "description",
    "latitude",
    "longitude",
    "gps_accuracy_m",
    "gps_unavailable_reason",
    "verification_status",
}


def update(db: Session, awareness_id: int, values: dict[str, Any]) -> None:
    set_clauses = []
    params: dict[str, Any] = {"awareness_id": awareness_id}
    for key, val in values.items():
        if key in ALLOWED_UPDATE_COLUMNS:
            set_clauses.append(f"{key} = :{key}")
            params[key] = val
    if set_clauses:
        sql = f"""
            UPDATE public.awareness_activity
            SET {', '.join(set_clauses)}, updated_at = CURRENT_TIMESTAMP
            WHERE awareness_id = :awareness_id
        """
        db.execute(text(sql), params)
