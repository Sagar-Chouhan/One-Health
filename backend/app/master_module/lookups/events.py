from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.master_module.locations.repository import ACTIVE_VILLAGE_FROM

def sector(db: Session, sector_code: str) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT sector_code, sector_name, population_label
            FROM public.sector_master 
            WHERE sector_code = :code 
               OR (sector_code = 'public' AND :code = 'human')
               OR (sector_code = 'human' AND :code = 'public')
            LIMIT 1
            """
        ),
        {"code": sector_code},
    ).mappings().one_or_none()
    return dict(row) if row else None


def event_types_for(db: Session, sector_code: str) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT
                event_type_id AS id,
                event_type_name AS name,
                is_other,
                suggested_alert
            FROM public.event_type_master
            WHERE (:sector = ANY (applicable_sectors) 
               OR 'all' = ANY (applicable_sectors)
               OR (:sector = 'human' AND 'public' = ANY (applicable_sectors))
               OR (:sector = 'public' AND 'human' = ANY (applicable_sectors)))
              AND is_active
            ORDER BY sort_order, event_type_name
            """
        ),
        {"sector": sector_code},
    ).mappings().all()
    return [dict(r) for r in rows]


def population_types_for(db: Session, sector_code: str) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT population_type_id AS id, population_type_name AS name, is_other
            FROM public.population_type_master
            WHERE (sector_code = :sector 
               OR (sector_code = 'public' AND :sector = 'human')
               OR (sector_code = 'human' AND :sector = 'public'))
              AND is_active
            ORDER BY sort_order, population_type_name
            """
        ),
        {"sector": sector_code},
    ).mappings().all()
    return [dict(r) for r in rows]


def get_population_type_by_id(db: Session, population_type_id: int) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT population_type_id, population_type_name, sector_code, is_active
            FROM public.population_type_master
            WHERE population_type_id = :id
            """
        ),
        {"id": population_type_id},
    ).mappings().one_or_none()
    return dict(row) if row else None


def population_subcategories_for(db: Session, population_type_id: int) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT subcategory_id AS id, subcategory_name AS name, is_other
            FROM public.population_subcategory_master
            WHERE population_type_id = :id
              AND is_active = TRUE
            ORDER BY sort_order, subcategory_name ASC
            """
        ),
        {"id": population_type_id},
    ).mappings().all()
    return [dict(r) for r in rows]


def villages_in_district(db: Session, district_lgd_code: int) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            f"""
            SELECT v.village_lgd_code, v.village_name, g.gram_panchayat_name, b.block_name
            {ACTIVE_VILLAGE_FROM}
              AND v.district_lgd_code = :district
            ORDER BY b.block_name, g.gram_panchayat_name, v.village_name
            """
        ),
        {"district": district_lgd_code},
    ).mappings().all()
    return [dict(r) for r in rows]


def event_type_in_sector(db: Session, event_type_id: int, sector_code: str) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT is_other FROM public.event_type_master
            WHERE event_type_id = :id 
              AND (:sector = ANY (applicable_sectors) 
               OR 'all' = ANY (applicable_sectors)
               OR (:sector = 'human' AND 'public' = ANY (applicable_sectors))
               OR (:sector = 'public' AND 'human' = ANY (applicable_sectors)))
              AND is_active
            """
        ),
        {"id": event_type_id, "sector": sector_code},
    ).mappings().one_or_none()
    return dict(row) if row else None


def population_in_sector(db: Session, population_type_id: int, sector_code: str) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT is_other FROM public.population_type_master
            WHERE population_type_id = :id 
              AND (sector_code = :sector 
               OR (sector_code = 'public' AND :sector = 'human')
               OR (sector_code = 'human' AND :sector = 'public'))
              AND is_active
            """
        ),
        {"id": population_type_id, "sector": sector_code},
    ).mappings().one_or_none()
    return dict(row) if row else None


def subcategory_in_population_type(db: Session, subcategory_id: int, population_type_id: int) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT subcategory_id, subcategory_name, is_other
            FROM public.population_subcategory_master
            WHERE subcategory_id = :sub_id AND population_type_id = :pop_id AND is_active = TRUE
            FOR KEY SHARE
            """
        ),
        {"sub_id": subcategory_id, "pop_id": population_type_id},
    ).mappings().one_or_none()
    return dict(row) if row else None


def village_district(db: Session, village_lgd_code: int) -> int | None:
    """The district of an active village whose whole hierarchy is active, or
    None if the village is unknown / inactive."""
    return db.execute(
        text(
            f"""
            SELECT v.district_lgd_code
            {ACTIVE_VILLAGE_FROM}
              AND v.village_lgd_code = :village
            """
        ),
        {"village": village_lgd_code},
    ).scalar_one_or_none()
