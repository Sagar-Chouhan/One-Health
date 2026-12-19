from fastapi import HTTPException
from sqlalchemy import text

from app.master_module.constants import ALERT_CATEGORY_OF_SECTOR, DEFAULT_ALERT_CATEGORY, SECTOR_OF_COHV_TYPE


SYSTEM_ROLES = frozenset({"COHV", "SUPERVISOR", "DISTRICT_ADMIN", "STATE_ADMIN", "SUPER_ADMIN", "NOHM_ADMIN"})
SYSTEM_SECTORS = frozenset({"public", *SECTOR_OF_COHV_TYPE.values()})
SYSTEM_ALERTS = frozenset({DEFAULT_ALERT_CATEGORY, *ALERT_CATEGORY_OF_SECTOR.values()})

# These links have no foreign key in the current PostgreSQL schema.
LEGACY_REFERENCES = {
    "awareness_topic_master": (
        "SELECT 1 FROM public.awareness_activity WHERE :id = ANY(awareness_topic_id)",
    ),
    "department_master": (
        "SELECT 1 FROM public.awareness_activity WHERE :id = ANY(department_id)",
        "SELECT 1 FROM public.success_story WHERE :id = ANY(department_id)",
        """SELECT 1 FROM public.volunteer_registration
           WHERE department_id = :id OR (department_id IS NULL AND department_name = ANY(:labels))""",
        "SELECT 1 FROM public.cohv_supervisor WHERE department_id IS NULL AND department_name = ANY(:labels)",
    ),
    "cohv_institution_type_master": (
        """SELECT 1 FROM public.volunteer_registration
           WHERE institution_type_id = :id OR (institution_type_id IS NULL
             AND department_id = :department AND institution_name = ANY(:labels))""",
    ),
    "population_subcategory_master": (
        "SELECT 1 FROM public.event_report WHERE subcategory_id = :id",
    ),
    "sector_master": (
        "SELECT 1 FROM public.alert_category_master WHERE :id = ANY(applicable_sectors)",
        "SELECT 1 FROM public.awareness_activity_master WHERE :id = ANY(applicable_sectors)",
        "SELECT 1 FROM public.coverage_parameter_master WHERE :id = ANY(applicable_sectors)",
        "SELECT 1 FROM public.event_type_master WHERE :id = ANY(applicable_sectors)",
        "SELECT 1 FROM public.meeting_type_master WHERE :id = ANY(applicable_sectors)",
        "SELECT 1 FROM public.sample_type_master WHERE :id = ANY(applicable_sectors)",
    ),
}

PARENT_LINKS = {
    "village_master": ("gram_panchayat_lgd_code", (
        "SELECT 1 FROM public.event_report WHERE village_lgd_code = :id",
        "SELECT 1 FROM public.awareness_activity WHERE village_lgd_code = :id",
        "SELECT 1 FROM public.alert WHERE village_lgd_code = :id",
        "SELECT 1 FROM public.referral WHERE village_lgd_code = :id",
        "SELECT 1 FROM public.sample_support WHERE village_lgd_code = :id",
    )),
    "cohv_institution_type_master": ("department_id", LEGACY_REFERENCES["cohv_institution_type_master"]),
    "population_subcategory_master": ("population_type_id", LEGACY_REFERENCES["population_subcategory_master"]),
    "population_type_master": ("sector_code", (
        "SELECT 1 FROM public.event_report WHERE population_type_id = :id",
    )),
}


def _labels(db, master, key, row):
    label_field = {
        "alert_category_master": "alert_category_name",
        "cohv_institution_type_master": "option_name",
        "department_master": "department_name",
    }.get(master)
    if not label_field:
        return []
    original = db.scalar(text("""
        SELECT label FROM public.master_original_label
        WHERE table_name = :master AND record_key = :key AND field = :field
    """), {"master": master, "key": str(key), "field": label_field})
    return [label for label in (row[label_field], original) if label is not None]


def _in_use(db, key, row, labels, queries):
    params = {"id": key, "labels": labels, "department": row.get("department_id")}
    return any(db.scalar(text(f"SELECT EXISTS ({query})"), params) for query in queries)


def _system_status(master, row, labels):
    return row.get("role_code") in SYSTEM_ROLES or (master == "alert_category_master" and bool(SYSTEM_ALERTS.intersection(labels)))


def lock_system_status_fields(db, master, rows):
    if master == "role_master":
        for row in rows:
            if row["is_active"] and _system_status(master, row, []):
                row["status_locked"] = True
    if master == "alert_category_master" and rows:
        originals = dict(db.execute(text("""
            SELECT record_key, label FROM public.master_original_label
            WHERE table_name = 'alert_category_master' AND field = 'alert_category_name'
              AND record_key = ANY(:keys)
        """), {"keys": [str(row["alert_category_id"]) for row in rows]}).all())
        for row in rows:
            labels = [row["alert_category_name"], originals.get(str(row["alert_category_id"]))]
            if row["is_active"] and _system_status(master, row, labels):
                row["status_locked"] = True
    return rows


def check_update(db, master, key, row, changes):
    if changes.get("is_active") is False and _system_status(master, row, _labels(db, master, key, row)):
        raise HTTPException(409, "This system record must remain active.")

    if master in PARENT_LINKS:
        field, queries = PARENT_LINKS[master]
        if field in changes and _in_use(db, key, row, _labels(db, master, key, row), queries):
            raise HTTPException(409, "This record is in use. Its parent cannot be changed.")


def check_delete(db, master, key, row):
    labels = _labels(db, master, key, row)
    if _system_status(master, row, labels) or (master == "sector_master" and key in SYSTEM_SECTORS):
        raise HTTPException(409, "This system record is required by OneHealth.")
    if _in_use(db, key, row, labels, LEGACY_REFERENCES.get(master, ())):
        raise HTTPException(409, "This record is in use and cannot be deleted.")
