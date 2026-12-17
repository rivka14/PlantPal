"""Plant identification behind an interface, so PlantNet can be swapped (e.g. Plant.id)."""

from typing import Protocol

from pydantic import BaseModel


class Candidate(BaseModel):
    scientific_name: str
    common_names: list[str]
    family: str | None = None
    score: float


class PlantIdentifier(Protocol):
    async def identify(self, image: bytes, *, organ: str = "auto") -> list[Candidate]:
        """Return candidates sorted by score, best first."""
        ...


class PlantNetIdentifier:
    """https://my.plantnet.org/ — TODO(phase 2): call POST /v2/identify/all with httpx."""

    def __init__(self, api_key: str) -> None:
        self.api_key = api_key

    async def identify(self, image: bytes, *, organ: str = "auto") -> list[Candidate]:
        raise NotImplementedError
