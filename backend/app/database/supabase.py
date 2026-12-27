"""Creates the two kinds of Supabase client the backend uses.

- User client: acts as one signed-in analyst. Postgres row-level security applies, so it
  can only read that analyst's own chats. Prefer this one.
- Service client: full access that skips row-level security. Use it for writes, and to
  read the filings tables. Always set or filter by the signed-in user's ID yourself.
"""

from supabase import AsyncClient, AsyncClientOptions, acreate_client

from app.config import settings


def _options(**kwargs) -> AsyncClientOptions:
    # The browser owns the login session; the backend only uses the token it is sent.
    return AsyncClientOptions(auto_refresh_token=False, persist_session=False, **kwargs)


async def create_user_client(access_token: str) -> AsyncClient:
    """Create one per request. Never share it: it carries that user's identity."""
    return await acreate_client(
        settings.supabase_url,
        settings.supabase_anon_key,
        # The key identifies our app; this header tells Postgres who the user is.
        _options(headers={"Authorization": f"Bearer {access_token}"}),
    )


async def create_service_client() -> AsyncClient:
    """Never sign a user in with this client: it would switch to that user's access."""
    return await acreate_client(
        settings.supabase_url,
        settings.supabase_service_role_key.get_secret_value(),
        _options(),
    )
