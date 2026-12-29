"""Works out who is making a request, and rejects it if they aren't signed in.

To protect a route, add a CurrentUser parameter:

    @router.get("/threads")
    async def list_threads(user: CurrentUser): ...

FastAPI runs the check before the route's own code, so signed-out requests never reach it.
"""

from dataclasses import dataclass
from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from supabase_auth.errors import AuthApiError, AuthError

from app.database.supabase import create_user_client

# Reads the "Authorization: Bearer <token>" header. auto_error=False gives us None when
# it's missing, so every sign-in failure below gets the same response.
bearer_scheme = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class AuthenticatedUser:
    id: UUID
    email: str


def _unauthorized() -> HTTPException:
    # Doesn't say why the token failed, as that would only help an attacker.
    return HTTPException(
        status.HTTP_401_UNAUTHORIZED,
        "Not signed in or session expired",
        headers={"WWW-Authenticate": "Bearer"},
    )


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
) -> AuthenticatedUser:
    if credentials is None:
        raise _unauthorized()

    token = credentials.credentials
    client = await create_user_client(token)
    try:
        # Supabase checks the signature and expiry, and that the user still exists.
        response = await client.auth.get_user(token)
    except AuthError as error:
        if isinstance(error, AuthApiError) and error.status in (401, 403):
            raise _unauthorized() from error
        # Supabase is down or rate limiting us. A 401 here would wrongly sign users out.
        raise HTTPException(
            status.HTTP_502_BAD_GATEWAY, "Could not reach the sign-in service"
        ) from error

    if response is None:
        raise _unauthorized()
    # The ID comes from Supabase's answer, never from anything the browser claims.
    return AuthenticatedUser(id=UUID(response.user.id), email=response.user.email)


CurrentUser = Annotated[AuthenticatedUser, Depends(get_current_user)]
