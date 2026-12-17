from datetime import UTC, datetime
from typing import Literal
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException, Response, status

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.mocks import fixtures
from verdant_api.schemas.common import Environment
from verdant_api.schemas.plants import (
    Plant,
    PlantCounts,
    PlantCreateFromScan,
    PlantCreateManual,
    PlantDetail,
    PlantList,
    PlantUpdate,
)
from verdant_api.services.watering import needs_water

router = APIRouter(prefix="/v1/plants", tags=["plants"], dependencies=[Depends(mock_only)])

Filter = Literal["all", "thirsty", "indoor", "outdoor"]


def _not_found() -> HTTPException:
    return HTTPException(
        status.HTTP_404_NOT_FOUND, {"code": "not_found", "message": "Plant not found"}
    )


def get_plant_or_404(plant_id: UUID) -> PlantDetail:
    p = fixtures.plant(plant_id)
    if p is None:
        raise _not_found()
    return p


@router.get("")
def list_plants(_: CurrentUser, filter: Filter = "all", q: str | None = None) -> PlantList:
    ps = fixtures.plants()
    counts = PlantCounts(total=len(ps), need_water=sum(needs_water(p.status) for p in ps))
    if filter == "thirsty":
        ps = [p for p in ps if needs_water(p.status)]
    elif filter in ("indoor", "outdoor"):
        ps = [p for p in ps if p.environment == Environment(filter)]
    if q:
        ps = [p for p in ps if q.lower() in p.common_name.lower()]
    return PlantList(plants=[fixtures.summary(p) for p in ps], counts=counts)


@router.post("", status_code=status.HTTP_201_CREATED)
def create_plant(body: PlantCreateFromScan | PlantCreateManual, _: CurrentUser) -> Plant:
    now = datetime.now(UTC)
    if isinstance(body, PlantCreateFromScan):
        base = fixtures.as_plant(fixtures.plants()[0])
        return base.model_copy(
            update={"id": uuid4(), "scan_id": body.scan_id, "room": body.room, "created_at": now}
        )
    return Plant(id=uuid4(), created_at=now, **body.model_dump(exclude={"photo_path"}))


@router.get("/{plant_id}")
def get_plant(plant_id: UUID, _: CurrentUser) -> PlantDetail:
    return get_plant_or_404(plant_id)


@router.patch("/{plant_id}")
def update_plant(plant_id: UUID, body: PlantUpdate, _: CurrentUser) -> PlantDetail:
    p = get_plant_or_404(plant_id)
    return p.model_copy(update=body.model_dump(exclude_unset=True))


@router.delete("/{plant_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_plant(plant_id: UUID, _: CurrentUser) -> Response:
    get_plant_or_404(plant_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
