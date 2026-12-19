from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

def list_active_training_masters(db: Session) -> list[dict[str, Any]]:
    """Return all active training master records ordered by sort_order."""
    query = text(
        """
        SELECT training_id, training_name, is_other, sort_order
        FROM public.training_master
        WHERE is_active = true
        ORDER BY sort_order ASC, training_id ASC
        """
    )
    rows = db.execute(query).mappings().all()
    return [dict(r) for r in rows]


def get_active_training_master(db: Session, training_id: int) -> dict[str, Any] | None:
    """Check if a training master item exists and is active."""
    query = text(
        """
        SELECT training_id, training_name, is_other, sort_order
        FROM public.training_master
        WHERE training_id = :training_id AND is_active = true
        """
    )
    row = db.execute(query, {"training_id": training_id}).mappings().one_or_none()
    return dict(row) if row else None
