"""chat_threads: one row per conversation, owned by one user.

This is what the sidebar of past conversations lists. The messages themselves are in
chat_messages.
"""

from datetime import datetime
from uuid import UUID

from sqlalchemy import ForeignKey, Index, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database.models.base import Base, CreatedAt, UUIDPrimaryKey


class ChatThread(Base):
    __tablename__ = "chat_threads"
    # Speeds up the sidebar query: one user's threads, most recent first.
    __table_args__ = (Index(None, "user_id", "updated_at"),)

    id: Mapped[UUIDPrimaryKey]
    # The owner, used to stop analysts opening each other's chats.
    # CASCADE: deleting a user deletes their threads.
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    title: Mapped[str | None]
    created_at: Mapped[CreatedAt]
    # Postgres only sets the initial value. The app must update it with each new message.
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now())
