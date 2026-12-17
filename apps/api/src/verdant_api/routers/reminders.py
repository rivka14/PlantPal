from uuid import UUID

from fastapi import APIRouter, Depends

from verdant_api.auth import CurrentUser
from verdant_api.deps import mock_only
from verdant_api.mocks import fixtures
from verdant_api.routers.plants import get_plant_or_404
from verdant_api.schemas.reminders import Reminder, ReminderUpdate

router = APIRouter(
    prefix="/v1/plants/{plant_id}/reminder", tags=["reminders"], dependencies=[Depends(mock_only)]
)


@router.get("")
def get_reminder(plant_id: UUID, _: CurrentUser) -> Reminder:
    get_plant_or_404(plant_id)
    return fixtures.reminder(plant_id)


@router.put("")
def put_reminder(plant_id: UUID, body: ReminderUpdate, _: CurrentUser) -> Reminder:
    get_plant_or_404(plant_id)
    return fixtures.reminder(plant_id).model_copy(update=body.model_dump())
