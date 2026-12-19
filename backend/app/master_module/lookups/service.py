import logging
from typing import Any
from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from app.master_module.lookups import events as master_repository

logger = logging.getLogger(__name__)

def get_population_subcategories(db: Session, population_type_id: int) -> dict[str, Any]:
    """Retrieve all active population subcategories for a given population_type_id.
    - If population_type_id does not exist: raises 404.
    - If population_type_id is inactive: raises 404.
    - If population_type_id exists but has no active subcategories: returns empty list.
    """
    try:
        pop_type = master_repository.get_population_type_by_id(db, population_type_id)
        if not pop_type:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Population type not found",
            )
        if not pop_type.get("is_active", True):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Population type not found",
            )

        subcategories = master_repository.population_subcategories_for(db, population_type_id)
        return {
            "success": True,
            "message": "Population subcategories fetched successfully",
            "population_type_id": population_type_id,
            "data": subcategories,
        }
    except HTTPException:
        raise
    except SQLAlchemyError as exc:
        logger.error("Database error retrieving population subcategories for type %s: %s", population_type_id, exc, exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while fetching population subcategories.",
        )
