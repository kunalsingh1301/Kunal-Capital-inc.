"""add new accounts to users

Supabase creates logins in its own auth.users table. This copies each one into our users
table, so that a new analyst can own chats straight away.

Revision ID: d2fafb2a0719
Revises: bbf2558eac49
Create Date: 2026-12-29 23:14:03.757403
"""

from collections.abc import Sequence

from alembic import op

revision: str = "d2fafb2a0719"
down_revision: str | Sequence[str] | None = "bbf2558eac49"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    # security definer: runs with our permissions, because Supabase's sign-up service
    # isn't allowed to write to the users table itself.
    # The empty search_path stops anyone substituting their own "users" table.
    op.execute("""
        create function public.sync_user_from_auth() returns trigger
        language plpgsql security definer set search_path = ''
        as $$
        begin
            insert into public.users (id, email) values (new.id, new.email)
            on conflict (id) do update set email = excluded.email;
            return new;
        end;
        $$
    """)
    # Only the trigger should run this function.
    op.execute("""
        revoke execute on function public.sync_user_from_auth()
        from public, anon, authenticated
    """)
    # Runs on sign-up, and again if someone changes their email address.
    op.execute("""
        create trigger sync_user_from_auth
        after insert or update of email on auth.users
        for each row execute function public.sync_user_from_auth()
    """)
    # Accounts created before this migration.
    op.execute("""
        insert into public.users (id, email) select id, email from auth.users
        on conflict (id) do nothing
    """)


def downgrade() -> None:
    op.execute("drop trigger sync_user_from_auth on auth.users")
    op.execute("drop function public.sync_user_from_auth()")
