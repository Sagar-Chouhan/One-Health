"""District API adapter over the shared geographic portal service."""
from fastapi import Depends
from sqlalchemy.orm import Session

from app.common.geographic_service import GeographicService
from app.database.session import get_db


class DistrictService(GeographicService):
    pass


def get_district_service(db: Session = Depends(get_db)) -> DistrictService:
    return DistrictService(db)
