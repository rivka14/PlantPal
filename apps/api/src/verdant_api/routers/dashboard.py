from fastapi import APIRouter, Depends

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.mocks import fixtures
from verdant_api.schemas.dashboard import Dashboard

router = APIRouter(prefix="/v1/dashboard", tags=["dashboard"], dependencies=[Depends(mock_only)])


@router.get("")
def get_dashboard(_: CurrentUser) -> Dashboard:
    return fixtures.dashboard()
