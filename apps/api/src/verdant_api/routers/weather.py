from fastapi import APIRouter, Depends, Query

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.mocks import fixtures
from verdant_api.schemas.weather import GeocodeResult, Weather

router = APIRouter(prefix="/v1", tags=["weather"], dependencies=[Depends(mock_only)])


@router.get("/weather")
def get_weather(
    _: CurrentUser, lat: float = Query(ge=-90, le=90), lon: float = Query(ge=-180, le=180)
) -> Weather:
    return fixtures.WEATHER


@router.get("/geocode")
def geocode(_: CurrentUser, q: str = Query(min_length=2)) -> list[GeocodeResult]:
    return [g for g in fixtures.GEOCODE if q.lower() in g.name.lower()] or fixtures.GEOCODE[:1]
