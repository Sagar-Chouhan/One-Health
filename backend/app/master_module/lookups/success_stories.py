from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

def active_department(db: Session, department_id: int) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT department_id, department_name, is_other
            FROM public.department_master
            WHERE department_id = :department_id AND is_active
            """
        ),
        {"department_id": department_id},
    ).mappings().one_or_none()
    return dict(row) if row else None


def list_departments(db: Session) -> list[dict[str, Any]]:
    rows = db.execute(
        text(
            """
            SELECT department_id, department_name
            FROM public.department_master
            WHERE is_active
            ORDER BY sort_order, department_name
            """
        )
    ).mappings().all()
    return [dict(row) for row in rows]


def active_departments(db: Session, department_ids: list[int]) -> list[dict[str, Any]]:
    if not department_ids:
        return []
    rows = db.execute(
        text(
            """
            SELECT department_id, department_name, is_other
            FROM public.department_master
            WHERE department_id = ANY(:ids) AND is_active
            ORDER BY department_id FOR KEY SHARE
            """
        ),
        {"ids": department_ids},
    ).mappings().all()
    return [dict(row) for row in rows]
