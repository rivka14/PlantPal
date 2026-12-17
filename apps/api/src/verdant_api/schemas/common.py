from enum import StrEnum

from pydantic import BaseModel


class Environment(StrEnum):
    indoor = "indoor"
    outdoor = "outdoor"


class Difficulty(StrEnum):
    easy = "easy"
    medium = "medium"
    hard = "hard"


class Accent(StrEnum):
    """Pastel card color from the design system."""

    yellow = "yellow"
    sky = "sky"
    pink = "pink"
    lilac = "lilac"
    green = "green"


class StatusKind(StrEnum):
    overdue = "overdue"
    due_today = "due_today"
    upcoming = "upcoming"


class WateringStatus(BaseModel):
    kind: StatusKind
    days: int = 0
    """overdue: days late · due_today: 0 · upcoming: days until due."""


class ErrorDetail(BaseModel):
    code: str
    message: str


class ErrorResponse(BaseModel):
    error: ErrorDetail
