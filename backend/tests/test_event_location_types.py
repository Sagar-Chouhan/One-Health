from datetime import date
from unittest import TestCase

from pydantic import ValidationError

from app.cohv_module.events.schemas import LOCATION_TYPES, EventReportForm, EventReportUpdate


class EventLocationTests(TestCase):
    def test_create_and_update(self):
        labels = ("Urban", "Rural", "Forest", "Forest-fringe Area", "Tribal")
        self.assertEqual(LOCATION_TYPES, labels)
        fields = dict(event_type_id=1, date=date.today(), time="11:00",
                      village_lgd_code=1, purpose_of_visit="Visit",
                      total_visits=1, population_type_id=1)
        for label in labels:
            for value in (label, label.upper()):
                with self.subTest(value=value):
                    form = EventReportForm(**fields, location_type=value)
                    self.assertEqual(form.location_type, label)
                    self.assertEqual(EventReportUpdate(location_type=value).location_type, label)
        for model, kwargs in ((EventReportForm, fields), (EventReportUpdate, {})):
            with self.assertRaises(ValidationError) as error:
                model(**kwargs, location_type="Unknown")
            self.assertEqual(error.exception.errors()[0]["loc"], ("location_type",))
