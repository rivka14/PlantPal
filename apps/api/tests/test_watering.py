from datetime import date

from verdant_api.schemas.common import StatusKind
from verdant_api.services.watering import watering_status

TODAY = date(2026, 12, 17)


def test_overdue():
    s = watering_status(date(2026, 12, 10), date(2026, 1, 1), 4, TODAY)
    assert (s.kind, s.days) == (StatusKind.overdue, 3)


def test_due_today():
    s = watering_status(date(2026, 12, 13), date(2026, 1, 1), 4, TODAY)
    assert (s.kind, s.days) == (StatusKind.due_today, 0)


def test_upcoming_uses_added_date_when_never_watered():
    s = watering_status(None, date(2026, 12, 15), 7, TODAY)
    assert (s.kind, s.days) == (StatusKind.upcoming, 5)
