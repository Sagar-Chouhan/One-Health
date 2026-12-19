from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

def active_activity(db: Session, activity_id: int) -> dict[str, Any] | None:
    row = db.execute(text("""
        SELECT awareness_activity_id, awareness_activity_name, applicable_sectors, is_other
        FROM public.awareness_activity_master
        WHERE awareness_activity_id = :id AND is_active
    """), {"id": activity_id}).mappings().one_or_none()
    return dict(row) if row else None


def active_topic(db: Session, topic_id: int) -> dict[str, Any] | None:
    row = db.execute(text("""
        SELECT awareness_topic_id, awareness_topic_name, is_other
        FROM public.awareness_topic_master
        WHERE awareness_topic_id = :id AND is_active
        FOR KEY SHARE
    """), {"id": topic_id}).mappings().one_or_none()
    return dict(row) if row else None


def active_topics(db: Session, topic_ids: list[int]) -> list[dict[str, Any]]:
    if not topic_ids:
        return []
    rows = db.execute(text("""
        SELECT awareness_topic_id, awareness_topic_name, is_other
        FROM public.awareness_topic_master
        WHERE awareness_topic_id = ANY(:ids) AND is_active
        ORDER BY awareness_topic_id FOR KEY SHARE
    """), {"ids": topic_ids}).mappings().all()
    return [dict(row) for row in rows]


def active_department(db: Session, department_id: int) -> dict[str, Any] | None:
    row = db.execute(text("""
        SELECT department_id, department_name, is_other
        FROM public.department_master
        WHERE department_id = :id AND is_active
        FOR KEY SHARE
    """), {"id": department_id}).mappings().one_or_none()
    return dict(row) if row else None


def active_departments(db: Session, department_ids: list[int]) -> list[dict[str, Any]]:
    if not department_ids:
        return []
    rows = db.execute(text("""
        SELECT department_id, department_name, is_other
        FROM public.department_master
        WHERE department_id = ANY(:ids) AND is_active
        ORDER BY department_id FOR KEY SHARE
    """), {"ids": department_ids}).mappings().all()
    return [dict(row) for row in rows]


def list_activity_types(db: Session) -> list[dict[str, Any]]:
    return [dict(row) for row in db.execute(text("""
        SELECT awareness_activity_id, awareness_activity_name, applicable_sectors, is_other
        FROM public.awareness_activity_master WHERE is_active
        ORDER BY sort_order, awareness_activity_name
    """)).mappings().all()]


def list_topics(db: Session) -> list[dict[str, Any]]:
    return [dict(row) for row in db.execute(text("""
        SELECT awareness_topic_id, awareness_topic_name, is_other
        FROM public.awareness_topic_master WHERE is_active
        ORDER BY sort_order, awareness_topic_name
    """)).mappings().all()]
