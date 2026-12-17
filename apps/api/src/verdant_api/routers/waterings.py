from datetime import UTC, datetime
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Query, Response, status

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.mocks import fixtures
from verdant_api.routers.plants import get_plant_or_404
from verdant_api.schemas.common import StatusKind, WateringStatus
from verdant_api.schemas.waterings import Heatmap, Watering, WateringCreate, WateringResult

router = APIRouter(
    prefix="/v1/plants/{plant_id}", tags=["waterings"], dependencies=[Depends(mock_only)]
)


@router.post("/waterings", status_code=status.HTTP_201_CREATED)
def log_watering(plant_id: UUID, body: WateringCreate, _: CurrentUser) -> WateringResult:
    p = get_plant_or_404(plant_id)
    watering = Watering(
        id=uuid4(), plant_id=plant_id, watered_at=body.watered_at or datetime.now(UTC)
    )
    status_ = WateringStatus(kind=StatusKind.upcoming, days=p.watering_interval_days)
    return WateringResult(watering=watering, status=status_)


@router.delete("/waterings/{watering_id}", status_code=status.HTTP_204_NO_CONTENT)
def undo_watering(plant_id: UUID, watering_id: UUID, _: CurrentUser) -> Response:
    get_plant_or_404(plant_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/heatmap")
def get_heatmap(plant_id: UUID, _: CurrentUser, weeks: int = Query(17, ge=1, le=53)) -> Heatmap:
    get_plant_or_404(plant_id)
    return fixtures.heatmap(weeks)
