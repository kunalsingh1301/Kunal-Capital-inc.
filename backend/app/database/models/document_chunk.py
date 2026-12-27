"""document_chunks: short passages cut from each filing. This is what search runs on.

Each chunk can be found in two ways, and the app merges the two result lists:
- by meaning, using embedding (semantic search with pgvector)
- by keywords, using search_vector (Postgres full-text search)

Citations point to chunks, so a chunk is also the passage an analyst sees as evidence.
"""

from typing import Any
from uuid import UUID

from pgvector.sqlalchemy import Vector
from sqlalchemy import Computed, ForeignKey, Index, UniqueConstraint, text
from sqlalchemy.dialects.postgresql import JSONB, TSVECTOR
from sqlalchemy.orm import Mapped, mapped_column

from app.database.models.base import Base, CreatedAt, UUIDPrimaryKey

# Must match the OpenAI embedding model's output size. Changing it needs a migration
# and re-embedding every chunk.
EMBEDDING_DIMENSIONS = 1536


class DocumentChunk(Base):
    __tablename__ = "document_chunks"
    __table_args__ = (
        # A filing can't have two chunks with the same number.
        UniqueConstraint("document_id", "chunk_index"),
        # HNSW finds the closest embeddings without comparing every row. Queries must
        # use cosine distance (<=>), or Postgres will ignore this index.
        Index(
            None,
            "embedding",
            postgresql_using="hnsw",
            postgresql_ops={"embedding": "vector_cosine_ops"},
        ),
        # GIN is the index type for searching inside a value: words in text, keys in JSON.
        Index(None, "search_vector", postgresql_using="gin"),
        Index(None, "metadata", postgresql_using="gin"),
    )

    id: Mapped[UUIDPrimaryKey]
    # CASCADE: deleting a filing deletes its chunks.
    document_id: Mapped[UUID] = mapped_column(
        ForeignKey("source_documents.id", ondelete="CASCADE")
    )
    # Order within the filing. Used to fetch the passages before and after a match.
    chunk_index: Mapped[int]
    # Optional, because not every passage has a detectable page or section.
    page: Mapped[int | None]
    section: Mapped[str | None]
    content: Mapped[str]
    token_count: Mapped[int]
    # The passage's meaning as a list of numbers, produced by OpenAI.
    embedding: Mapped[list[float]] = mapped_column(Vector(EMBEDDING_DIMENSIONS))
    # Computed: Postgres builds this from content and keeps it in sync. Never set it.
    search_vector: Mapped[str] = mapped_column(
        TSVECTOR, Computed("to_tsvector('english', content)", persisted=True)
    )
    # The column is called "metadata", but SQLAlchemy reserves that name on models,
    # so in Python it is chunk_metadata.
    chunk_metadata: Mapped[dict[str, Any]] = mapped_column(
        "metadata", JSONB, server_default=text("'{}'::jsonb")
    )
    created_at: Mapped[CreatedAt]
