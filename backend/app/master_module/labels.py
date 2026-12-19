from sqlalchemy import text

from app.master_module.constants import sector_of_cohv_type


def _installed(db):
    return db.execute(text("SELECT to_regclass('public.master_original_label') IS NOT NULL")).scalar()


def geography_labels(db):
    aliases = {"states": [], "districts": []}
    if not _installed(db):
        return aliases

    states = db.execute(text("""
        SELECT s.state_name AS name, original.label AS original_name
        FROM public.master_original_label original
        JOIN public.state_master s ON s.state_lgd_code::text = original.record_key
        WHERE original.table_name = 'state_master' AND original.field = 'state_name'
          AND original.label <> s.state_name
    """)).mappings()
    aliases["states"] = [dict(row) for row in states]
    districts = db.execute(text("""
        SELECT s.state_name AS state, d.district_name AS name, original.label AS original_name
        FROM public.master_original_label original
        JOIN public.district_master d ON d.district_lgd_code::text = original.record_key
        JOIN public.state_master s ON s.state_lgd_code = d.state_lgd_code
        WHERE original.table_name = 'district_master' AND original.field = 'district_name'
          AND original.label <> d.district_name
    """)).mappings()
    aliases["districts"] = [dict(row) for row in districts]
    return aliases


def reporting_sector(db, department_id, department_name):
    """Resolve routing from the original department label once a display name is edited."""
    if department_id is not None and _installed(db):
        original = db.execute(text("""
            SELECT label FROM public.master_original_label
            WHERE table_name = 'department_master' AND field = 'department_name' AND record_key = :key
        """), {"key": str(department_id)}).scalar()
        if original:
            return sector_of_cohv_type(original)
    return sector_of_cohv_type(department_name)


def original_alert_category_id(db, name):
    if not _installed(db):
        return None
    return db.execute(text("""
        SELECT category.alert_category_id
        FROM public.master_original_label original
        JOIN public.alert_category_master category ON category.alert_category_id::text = original.record_key
        WHERE original.table_name = 'alert_category_master' AND original.field = 'alert_category_name'
          AND original.label = :name AND category.is_active
        ORDER BY category.alert_category_id LIMIT 1
    """), {"name": name}).scalar()
