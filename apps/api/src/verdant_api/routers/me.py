from fastapi import APIRouter, Depends

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.mocks import fixtures
from verdant_api.schemas.profile import Profile, ProfileUpdate

router = APIRouter(prefix="/v1/me", tags=["me"], dependencies=[Depends(mock_only)])


@router.get("")
def get_me(user: CurrentUser) -> Profile:
    return fixtures.PROFILE.model_copy(update={"id": user.id})


@router.patch("")
def update_me(body: ProfileUpdate, user: CurrentUser) -> Profile:
    return fixtures.PROFILE.model_copy(
        update={"id": user.id, **body.model_dump(exclude_unset=True)}
    )
