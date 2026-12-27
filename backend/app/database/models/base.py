"""Shared building blocks for every table.

- Base: the parent class of all models. It keeps the list of tables that Alembic
  compares with the real database to work out migrations.
- UUIDPrimaryKey, CreatedAt: column definitions reused by several tables.
"""

from datetime import datetime
from typing import Annotated, Any, ClassVar
from uuid import UUID

from sqlalchemy import DateTime, MetaData, func, text
from sqlalchemy.orm import DeclarativeBase, mapped_column

# Gives constraints and indexes predictable names (e.g. "uq_users_email"),
# so later migrations can refer to them.
NAMING_CONVENTION = {
    "ix": "ix_%(table_name)s_%(column_0_N_name)s",
    "uq": "uq_%(table_name)s_%(column_0_N_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)
    # Every datetime column stores its timezone, avoiding UTC/local mix-ups.
    type_annotation_map: ClassVar[dict[Any, Any]] = {datetime: DateTime(timezone=True)}


# server_default means Postgres fills in the value, not Python. Rows written through
# the Supabase client, which bypasses these models, therefore get it too.
UUIDPrimaryKey = Annotated[
    UUID, mapped_column(primary_key=True, server_default=text("gen_random_uuid()"))
]
CreatedAt = Annotated[datetime, mapped_column(server_default=func.now())]
