"""Supabase JWT verification.

Every /v1 endpoint depends on `current_user`. In MOCK_MODE a missing token is allowed and
resolves to a fixed demo user, so the mobile app can work before auth exists.
"""

from dataclasses import dataclass
from functools import lru_cache
from typing import Annotated
from uuid import UUID

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from verdant_api.config import Settings, get_settings

DEMO_USER_ID = UUID("00000000-0000-0000-0000-000000000001")

_bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class User:
    id: UUID
    token: str | None


@lru_cache
def _jwks_client(supabase_url: str) -> jwt.PyJWKClient:
    return jwt.PyJWKClient(f"{supabase_url}/auth/v1/.well-known/jwks.json")


def _unauthorized(message: str) -> HTTPException:
    return HTTPException(
        status.HTTP_401_UNAUTHORIZED,
        detail={"code": "unauthorized", "message": message},
    )


def _decode(token: str, settings: Settings) -> dict:
    options = {"require": ["sub", "exp"]}
    if settings.supabase_jwt_secret:
        return jwt.decode(
            token,
            settings.supabase_jwt_secret,
            algorithms=["HS256"],
            audience="authenticated",
            options=options,
        )
    key = _jwks_client(settings.supabase_url).get_signing_key_from_jwt(token)
    return jwt.decode(
        token, key.key, algorithms=["ES256", "RS256"], audience="authenticated", options=options
    )


def current_user(
    creds: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> User:
    if settings.mock_mode:
        return User(id=DEMO_USER_ID, token=creds.credentials if creds else None)
    if creds is None:
        raise _unauthorized("Missing bearer token")
    try:
        claims = _decode(creds.credentials, settings)
    except jwt.PyJWTError as exc:
        raise _unauthorized("Invalid or expired token") from exc
    return User(id=UUID(claims["sub"]), token=creds.credentials)


CurrentUser = Annotated[User, Depends(current_user)]
