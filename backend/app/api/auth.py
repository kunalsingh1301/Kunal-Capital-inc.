"""Routes about the signed-in user."""

from fastapi import APIRouter

from app.auth.dependencies import AuthenticatedUser, CurrentUser

router = APIRouter()


@router.get("/me")
async def me(user: CurrentUser) -> AuthenticatedUser:
    """Who the backend thinks is signed in. Returns 401 without a valid token."""
    return user
