from typing import Annotated

from fastapi import Depends

from verdant_api.auth import CurrentUser
from verdant_api.config import Settings, get_settings
from verdant_api.errors import not_implemented


def mock_only(_: CurrentUser, settings: Annotated[Settings, Depends(get_settings)]) -> None:
    """Router-level guard: serve fixtures in MOCK_MODE, 501 otherwise.

    Depends on the current user so authentication (401) is always checked first.
    Remove it from a router once that router has a real implementation.
    """
    if not settings.mock_mode:
        raise not_implemented()
