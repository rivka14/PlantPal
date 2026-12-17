from uuid import UUID

from pydantic import BaseModel


class Profile(BaseModel):
    id: UUID
    display_name: str | None = None
    country: str | None = None
    city: str | None = None
    lat: float | None = None
    lon: float | None = None
    timezone: str | None = None


class ProfileUpdate(BaseModel):
    display_name: str | None = None
    country: str | None = None
    city: str | None = None
    lat: float | None = None
    lon: float | None = None
    timezone: str | None = None
