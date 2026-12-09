"""Окружение Alembic: подключение через DATABASE_URL без ORM."""
import os
from logging.config import fileConfig

from alembic import context

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Метаданные ORM не используются: миграции пишутся на SQL (op.execute).
target_metadata = None


def database_url():
    url = os.environ.get('DATABASE_URL', 'postgres://app:app@localhost:5432/app')
    # SQLAlchemy (движок Alembic) понимает схему postgresql://, не postgres://
    return url.replace('postgres://', 'postgresql://', 1)


def run_migrations_offline():
    context.configure(url=database_url(), target_metadata=target_metadata,
                      literal_binds=True, dialect_opts={'paramstyle': 'named'})
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    from sqlalchemy import create_engine
    connectable = create_engine(database_url())
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
