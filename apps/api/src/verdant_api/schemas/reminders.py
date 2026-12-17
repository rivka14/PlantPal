from datetime import time
from uuid import UUID

from pydantic import BaseModel, Field


class ReminderUpdate(BaseModel):
    time: time
    interval_days: int = Field(gt=0)
    adjust_for_weather: bool = True
    enabled: bool = True


class AiSuggestion(BaseModel):
    interval_days: int
    text: str


class Reminder(ReminderUpdate):
    plant_id: UUID
    ai_suggestion: AiSuggestion | None = None
