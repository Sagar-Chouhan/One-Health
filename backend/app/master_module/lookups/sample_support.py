from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

def list_types(db: Session) -> list[dict[str, Any]]:
    return [
        dict(row)
        for row in db.execute(
            text(
                """
                SELECT sample_type_id, sample_type_name,
                       applicable_sectors, is_other
                FROM public.sample_type_master
                WHERE is_active
                ORDER BY sort_order, sample_type_name
                """
            )
        ).mappings().all()
    ]


def sample_type(db: Session, sample_type_id: int) -> dict[str, Any] | None:
    row = db.execute(
        text(
            """
            SELECT sample_type_id, sample_type_name, applicable_sectors
            FROM public.sample_type_master
            WHERE sample_type_id = :id AND is_active
            """
        ),
        {"id": sample_type_id},
    ).mappings().one_or_none()
    return dict(row) if row else None
