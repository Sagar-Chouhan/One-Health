"""Geographic portal rules with replaceable query and report adapters."""
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.common import reporting
from app.database.session import get_db
from app.common import geographic_repository as repository
from app.district_module.schemas import DistrictPeriod


class GeographicService:
    def __init__(self, db: Session, *, queries=repository, report_builder=reporting):
        self.db = db
        self.queries = queries
        self.report_builder = report_builder

    @staticmethod
    def _dates(period: DistrictPeriod) -> dict:
        return {'from_date': period.from_date, 'to_date': period.to_date}

    def summary(self, scope, period):
        return self.queries.summary(self.db, scope, **self._dates(period))

    def supervisor_performance(self, scope, period):
        return self.queries.supervisors(self.db, scope, **self._dates(period))

    def supervisors(self, scope, period, page, page_size):
        rows = self.supervisor_performance(scope, period)
        return {'data': rows[(page - 1) * page_size:page * page_size], 'total': len(rows), 'page': page, 'page_size': page_size}

    def supervisor(self, scope, period, supervisor_id):
        self._require_supervisor(scope, supervisor_id)
        row = next((row for row in self.supervisor_performance(scope, period) if row['supervisor_id'] == supervisor_id), None)
        if row is None:
            raise HTTPException(404, f"Supervisor not found in your {self._scope_name(scope)}.")
        return row

    @staticmethod
    def _scope_name(scope):
        if getattr(scope, 'role_code', None) == 'NOHM_ADMIN':
            return 'nohm'
        return 'district' if getattr(scope, 'district_lgd_code', None) is not None else 'state'

    def _require_supervisor(self, scope, supervisor_id):
        if not self.queries.find_supervisor(self.db, scope, supervisor_id):
            raise HTTPException(404, f"Supervisor not found in your {self._scope_name(scope)}.")

    def volunteers(self, scope, period, *, page=1, page_size=25, supervisor_id=None, status=None):
        if supervisor_id:
            self._require_supervisor(scope, supervisor_id)
        return self.queries.volunteers(self.db, scope, page=page, page_size=page_size,
                                       supervisor_id=supervisor_id, status=status, **self._dates(period))

    def volunteer(self, scope, period, volunteer_id):
        result = self.queries.volunteers(self.db, scope, volunteer_id=volunteer_id, page_size=1, **self._dates(period))
        if not result['data']:
            raise HTTPException(404, f"Volunteer not found in your {self._scope_name(scope)}.")
        return result['data'][0]

    def registrations(self, scope, *, page, page_size, status=None):
        return self.queries.volunteers(self.db, scope, page=page, page_size=page_size, status=status)

    def alerts(self, scope, period, *, page, page_size):
        return self.queries.alerts(self.db, scope, page=page, page_size=page_size, **self._dates(period))

    def verifications(self, scope, period, *, page, page_size, record_type=None):
        if record_type is not None and record_type not in self.queries.RECORDS:
            raise HTTPException(422, 'Unsupported record type.')
        return self.queries.records(self.db, scope, page=page, page_size=page_size,
                                    record_type=record_type, **self._dates(period))

    def report(self, scope, period, report_type):
        if report_type not in self.report_builder.REPORT_TYPES:
            raise HTTPException(422, 'Unsupported report type. Choose: ' + ', '.join(self.report_builder.REPORT_TYPES))
        result = self.report_builder.build_scoped_report(
            self.db, ids=self.queries.volunteer_ids(self.db, scope),
            supervisor={'name': scope.account_name, 'code': str(scope.admin_id),
                        'district': getattr(scope, 'district_name', None), 'state': scope.state_name},
            report_type=report_type, from_date=period.from_date.isoformat() if period.from_date else None,
            to_date=period.to_date.isoformat() if period.to_date else None,
              district_scope=((scope.state_lgd_code, getattr(scope, 'district_lgd_code', None))
                              if scope.state_lgd_code is not None else None),
        )
        result.pop('supervisor', None)
        result[self._scope_name(scope)] = scope.model_dump()
        return result

    def stories(self, scope, *, page, page_size):
        return self.queries.stories(self.db, scope, page=page, page_size=page_size)


def get_geographic_service(db: Session = Depends(get_db)) -> GeographicService:
    return GeographicService(db)
