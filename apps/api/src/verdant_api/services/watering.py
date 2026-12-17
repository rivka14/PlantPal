"""Pure watering logic. Status, heatmap and streak are computed, never stored."""

from datetime import date, timedelta

from verdant_api.schemas.common import StatusKind, WateringStatus


def next_due(last_watered: date | None, added: date, interval_days: int) -> date:
    """The next day the plant should be watered."""
    return (last_watered or added) + timedelta(days=interval_days)


def watering_status(
    last_watered: date | None, added: date, interval_days: int, today: date
) -> WateringStatus:
    due = next_due(last_watered, added, interval_days)
    delta = (due - today).days
    if delta < 0:
        return WateringStatus(kind=StatusKind.overdue, days=-delta)
    if delta == 0:
        return WateringStatus(kind=StatusKind.due_today, days=0)
    return WateringStatus(kind=StatusKind.upcoming, days=delta)


def needs_water(status: WateringStatus) -> bool:
    return status.kind in (StatusKind.overdue, StatusKind.due_today)


# TODO(phase 1): heatmap(waterings, added, interval_days, start, end) -> list[HeatmapDay]
# and stats (on_time_pct, current_streak, missed). See docs/api-contract.md for the rules.
