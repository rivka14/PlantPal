from datetime import date, datetime
from enum import StrEnum
from uuid import UUID

from pydantic import BaseModel

from verdant_api.schemas.common import WateringStatus


class WateringCreate(BaseModel):
    watered_at: datetime | None = None
    """Defaults to now."""


class Watering(BaseModel):
    id: UUID
    plant_id: UUID
    watered_at: datetime


class WateringResult(BaseModel):
    watering: Watering
    status: WateringStatus


class HeatmapState(StrEnum):
    on_time = "on_time"
    late = "late"
    missed = "missed"
    not_due = "not_due"


class HeatmapDay(BaseModel):
    date: date
    state: HeatmapState


class HeatmapStats(BaseModel):
    on_time_pct: int
    current_streak: int
    missed: int


class Heatmap(BaseModel):
    start: date
    end: date
    days: list[HeatmapDay]
    stats: HeatmapStats
