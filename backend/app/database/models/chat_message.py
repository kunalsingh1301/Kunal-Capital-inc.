"""chat_messages: every question and answer in a conversation, in order.

A message is either from the analyst ("user") or from the copilot ("assistant").
The evidence for an assistant message is in message_citations.
"""

from typing import Any
from uuid import UUID

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.database.models.base import Base, CreatedAt, UUIDPrimaryKey


class ChatMessage(Base):
    __tablename__ = "chat_messages"
    __table_args__ = (
        # Two messages can't take the same place in a thread.
        UniqueConstraint("thread_id", "position"),
        # Postgres rejects any other role.
        CheckConstraint("role in ('user', 'assistant')", name="role"),
    )

    id: Mapped[UUIDPrimaryKey]
    # CASCADE: deleting a thread deletes its messages.
    thread_id: Mapped[UUID] = mapped_column(
        ForeignKey("chat_threads.id", ondelete="CASCADE")
    )
    # Sort by this, not created_at: a question and answer saved in one transaction
    # get the same timestamp.
    position: Mapped[int]
    role: Mapped[str]
    content: Mapped[str]
    # The message in the frontend AI SDK's format, for restoring the chat UI.
    # none_as_null stores None as a real SQL NULL instead of the JSON value null.
    parts: Mapped[list[dict[str, Any]] | None] = mapped_column(JSONB(none_as_null=True))
    # LLM token usage. Only set on assistant messages.
    usage: Mapped[dict[str, Any] | None] = mapped_column(JSONB(none_as_null=True))
    created_at: Mapped[CreatedAt]
