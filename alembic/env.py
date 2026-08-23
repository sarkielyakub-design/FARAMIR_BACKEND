from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from app.core.config import settings
from app.db.base import Base


# ============================================================
# ALEMBIC CONFIGURATION
# ============================================================

config = context.config

# Use the application's DATABASE_URL from .env.
# This keeps the database configuration in one place.
config.set_main_option(
    "sqlalchemy.url",
    settings.DATABASE_URL,
)


# ============================================================
# LOGGING
# ============================================================

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# ============================================================
# MODEL METADATA
# ============================================================
#
# app.db.base imports ALL SQLAlchemy models:
#
# User
# Package
# Ticket
# Booking
# ContactMessage
# FlightBooking
# FlightBookingHistory
# Perfume
# Chat
# TokenBlacklist
#
# Therefore Base.metadata contains the complete Faramir schema.

target_metadata = Base.metadata


# ============================================================
# OFFLINE MIGRATIONS
# ============================================================

def run_migrations_offline() -> None:
    """
    Run migrations in offline mode.

    Generates SQL without establishing a database connection.
    """

    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={
            "paramstyle": "named",
        },
    )

    with context.begin_transaction():
        context.run_migrations()


# ============================================================
# ONLINE MIGRATIONS
# ============================================================

def run_migrations_online() -> None:
    """
    Run migrations against the configured database.
    """

    connectable = engine_from_config(
        config.get_section(
            config.config_ini_section,
            {},
        ),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


# ============================================================
# RUN
# ============================================================

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()