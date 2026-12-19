"""State portal service using the shared, account-scoped oversight queries."""
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.common.geographic_service import GeographicService


class StateService(GeographicService):
    pass


def get_state_service(db: Session = Depends(get_db)) -> StateService:
    return StateService(db)
