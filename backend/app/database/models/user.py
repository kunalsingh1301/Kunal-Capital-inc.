"""users: one row per analyst who can sign in.

Supabase Auth handles passwords and sessions in its own auth.users table. This table
is our app's copy of the user, so that chat threads have an owner to point to.
"""

from uuid import UUID

from sqlalchemy.orm import Mapped, mapped_column

from app.database.models.base import Base, CreatedAt


class User(Base):
    __tablename__ = "users"

    # Same value as Supabase's auth.users.id, so it has no default here.
    # The foreign key to auth.users is added in the migration, because Supabase
    # owns that table and we don't model it.
    id: Mapped[UUID] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True)
    created_at: Mapped[CreatedAt]
