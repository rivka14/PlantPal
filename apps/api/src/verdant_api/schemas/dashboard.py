from datetime import date

from pydantic import BaseModel

from verdant_api.schemas.plants import PlantSummary
from verdant_api.schemas.weather import Weather


class Task(PlantSummary):
    watered_today: bool


class Dashboard(BaseModel):
    date: date
    streak_days: int
    due_today_total: int
    done_today: int
    weather: Weather | None
    next_up: PlantSummary | None
    tasks: list[Task]
