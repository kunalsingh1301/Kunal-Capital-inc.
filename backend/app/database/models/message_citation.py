"""message_citations: links an answer to the filing passages that support it.

One row per citation: "this assistant message is backed by this chunk". This is what
lets an analyst click a citation and see the exact source text.
"""

from uuid import UUID

from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database.models.base import Base, CreatedAt, UUIDPrimaryKey


class MessageCitation(Base):
    __tablename__ = "message_citations"
    # Each citation number is used once per message.
    __table_args__ = (UniqueConstraint("message_id", "position"),)

    id: Mapped[UUIDPrimaryKey]
    # CASCADE: deleting a message deletes its citations.
    message_id: Mapped[UUID] = mapped_column(
        ForeignKey("chat_messages.id", ondelete="CASCADE")
    )
    # Deliberately no CASCADE: Postgres refuses to delete a cited chunk, so old answers
    # can always be checked against their source.
    chunk_id: Mapped[UUID] = mapped_column(ForeignKey("document_chunks.id"), index=True)
    # Order of the citation within the answer.
    position: Mapped[int]
    created_at: Mapped[CreatedAt]
