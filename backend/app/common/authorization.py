from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.orm import Session


def check_supervisor_jurisdiction(db: Session, supervisor_id: int, volunteer_id: int) -> bool:
    """Check the volunteer's direct assignment to the authenticated supervisor."""
    return db.execute(
        text("""
            SELECT EXISTS (
                SELECT 1 FROM public.volunteer_registration
                WHERE volunteer_id = :v_id AND supervisor_id = :s_id
            )
        """),
        {"v_id": volunteer_id, "s_id": supervisor_id},
    ).scalar_one()


def authorize_record_update(
    db: Session,
    actor: dict,
    record_volunteer_id: int,
    current_status: str | None = None,
    requested_status: str | None = None,
    entity_name: str = "record",
) -> None:
    """Validate update permissions for an actor modifying an entity.
    - COHV: Must be the owner, cannot modify if current status is VERIFIED or CLOSED,
      cannot set requested status to VERIFIED or CLOSED.
    - SUPERVISOR: Must be the assigned supervisor, can update verification_status.
    - ADMIN: Unrestricted.
    """
    role = actor.get("role")
    if role == "COHV":
        volunteer_id = actor.get("volunteer_id")
        if record_volunteer_id != volunteer_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "code": "FORBIDDEN",
                    "message": f"You are not authorized to modify this {entity_name}.",
                },
            )
        if current_status in ("VERIFIED", "CLOSED"):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "code": "FORBIDDEN",
                    "message": f"Verified or closed {entity_name}s cannot be modified by volunteers.",
                },
            )
        if requested_status in ("VERIFIED", "CLOSED"):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "code": "FORBIDDEN",
                    "message": f"Only a supervisor or administrator can mark a {entity_name} as verified or closed.",
                },
            )
    elif role == "SUPERVISOR":
        supervisor_id = actor.get("supervisor_id")
        if not check_supervisor_jurisdiction(db, supervisor_id, record_volunteer_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "code": "FORBIDDEN",
                    "message": f"You are not authorized to modify {entity_name}s outside your assigned jurisdiction.",
                },
            )
    elif role == "ADMIN":
        pass
    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={"code": "FORBIDDEN", "message": "Unauthorized role for this operation."},
        )
