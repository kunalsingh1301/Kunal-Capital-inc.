"""source_documents: one row per SEC filing (e.g. Apple's 2025 10-K).

Stores the filing's details and its full text as Markdown, so filings can be re-chunked
or inspected without the original HTML. The searchable pieces are in document_chunks.
"""

from datetime import date

from sqlalchemy import Index
from sqlalchemy.orm import Mapped, mapped_column

from app.database.models.base import Base, CreatedAt, UUIDPrimaryKey


class SourceDocument(Base):
    __tablename__ = "source_documents"
    # Speeds up lookups such as "Apple's filings for 2023".
    __table_args__ = (Index(None, "ticker", "fiscal_year"),)

    id: Mapped[UUIDPrimaryKey]
    ticker: Mapped[str]
    company_name: Mapped[str]
    # SEC's company ID. Text, because it has leading zeros ("0000320193").
    cik: Mapped[str]
    filing_type: Mapped[str]
    # filing_date is when it was submitted; report_date is when the period it covers ended.
    filing_date: Mapped[date]
    report_date: Mapped[date]
    fiscal_year: Mapped[int]
    # SEC's unique ID for the filing. Lets ingestion skip filings already loaded.
    accession_number: Mapped[str] = mapped_column(unique=True)
    source_url: Mapped[str]
    content_markdown: Mapped[str]
    created_at: Mapped[CreatedAt]
