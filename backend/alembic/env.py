"""Runs whenever an `alembic` command is used.

Connects Alembic to our database URL (from app.config) and our tables (from
app.database.models), so it can compare the two and apply migrations.
"""

from logging.config import fileConfig

from sqlalchemy import create_engine, pool

from alembic import context
from app.config import settings
from app.database.models import Base

fileConfig(context.config.config_file_name, disable_existing_loggers=False)

DATABASE_URL = settings.database_url.get_secret_value()


def include_object(obj, name, type_, reflected, compare_to) -> bool:
    # users.id references Supabase's auth.users, which our models can't declare.
    # Without this, autogenerate would try to drop that foreign key.
    return not (
        type_ == "foreign_key_constraint"
        and reflected
        and obj.referred_table.schema == "auth"
    )


def run_migrations_offline() -> None:
    """`alembic upgrade head --sql`: print the SQL without connecting."""
    context.configure(
        url=DATABASE_URL,
        target_metadata=Base.metadata,
        literal_binds=True,
        include_object=include_object,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    engine = create_engine(DATABASE_URL, poolclass=pool.NullPool)
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=Base.metadata,
            include_object=include_object,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
