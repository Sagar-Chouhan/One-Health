from fastapi import Depends
from sqlalchemy.orm import Session

from app.common.geographic_service import GeographicService
from app.database.session import get_db


class NohmService(GeographicService):
    pass


def get_nohm_service(db: Session = Depends(get_db)) -> NohmService:
    return NohmService(db)
