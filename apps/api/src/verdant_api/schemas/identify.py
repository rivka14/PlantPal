"""POST /v1/identify request + the Server-Sent Events it streams.

Wire format: `event: <type>\\ndata: <json>\\n\\n`. Events, in order:
  step (×4 started/done pairs) → result → care_plan_delta (×N) → done
  or, at any point, error.
"""

from enum import StrEnum
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field

from verdant_api.schemas.common import Difficulty, Environment
from verdant_api.schemas.weather import Weather


class IdentifyRequest(BaseModel):
    photo_path: str
    environment: Environment
    lat: float | None = None
    lon: float | None = None
    city: str | None = None
    country: str | None = None
    scan_id: UUID | None = None
    """Pass to regenerate an existing scan."""


class StepId(StrEnum):
    read_leaf = "read_leaf"
    identify = "identify"
    weather = "weather"
    care_plan = "care_plan"


class StepEvent(BaseModel):
    id: StepId
    state: Literal["started", "done"]


class IdentifiedPlant(BaseModel):
    common_name: str
    scientific_name: str
    plant_type: str
    confidence: float = Field(ge=0, le=1)
    photo_url: str | None = None


class ClimateFit(BaseModel):
    score: int = Field(ge=0, le=10)
    explanation: str


class ResultEvent(BaseModel):
    scan_id: UUID
    plant: IdentifiedPlant
    difficulty: Difficulty
    weather: Weather
    climate_fit: ClimateFit
    watering_interval_days: int
    light: str
    chips: list[str]


class CarePlanDeltaEvent(BaseModel):
    text: str


class DoneEvent(BaseModel):
    scan_id: UUID


class IdentifyErrorCode(StrEnum):
    not_a_plant = "not_a_plant"
    low_confidence = "low_confidence"
    upstream_error = "upstream_error"


class ErrorEvent(BaseModel):
    code: IdentifyErrorCode
    message: str
