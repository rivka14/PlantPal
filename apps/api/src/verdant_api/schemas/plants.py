from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field

from verdant_api.schemas.common import Accent, Difficulty, Environment, WateringStatus
from verdant_api.schemas.weather import Weather


class PlantBase(BaseModel):
    common_name: str
    scientific_name: str | None = None
    plant_type: str | None = None
    difficulty: Difficulty = Difficulty.easy
    environment: Environment = Environment.indoor
    room: str | None = None
    watering_interval_days: int = Field(default=7, gt=0)
    light: str | None = None
    care_plan: str | None = None
    climate_fit_score: int | None = Field(default=None, ge=0, le=10)
    climate_fit_note: str | None = None


class Plant(PlantBase):
    id: UUID
    scan_id: UUID | None = None
    photo_url: str | None = None
    accent: Accent = Accent.green
    created_at: datetime


class PlantSummary(BaseModel):
    id: UUID
    common_name: str
    room: str | None = None
    environment: Environment
    photo_url: str | None = None
    accent: Accent
    status: WateringStatus


class PlantDetail(Plant):
    status: WateringStatus
    last_watered_at: datetime | None = None
    weather: Weather | None = None


class PlantCounts(BaseModel):
    total: int
    need_water: int


class PlantList(BaseModel):
    plants: list[PlantSummary]
    counts: PlantCounts


class PlantCreateFromScan(BaseModel):
    """Add to My Plants: copy the AI result of a scan."""

    scan_id: UUID
    room: str | None = None


class PlantCreateManual(PlantBase):
    """Manual add (fallback when there's no scan)."""

    photo_path: str | None = None


class PlantUpdate(BaseModel):
    common_name: str | None = None
    room: str | None = None
    environment: Environment | None = None
    watering_interval_days: int | None = Field(default=None, gt=0)
    light: str | None = None
