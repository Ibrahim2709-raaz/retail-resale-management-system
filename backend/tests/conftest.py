import os
from collections.abc import Iterator

import psycopg
import pytest
from psycopg import sql
from sqlalchemy.engine import make_url

TEST_DATABASE_URL = os.environ.get(
    "TEST_DATABASE_URL",
    "postgresql+psycopg://rrms_user:rrms_password@localhost:5433/rrms_test",
)

# Tests empty the database they run on, so refuse anything not named as a test database.
if not (make_url(TEST_DATABASE_URL).database or "").endswith("_test"):
    raise RuntimeError("TEST_DATABASE_URL must name a database ending in '_test'.")

# The app reads its settings on import, so this must come before any app import.
os.environ["DATABASE_URL"] = TEST_DATABASE_URL

from alembic.config import Config
from sqlalchemy.orm import Session

from alembic import command
from app.db.session import engine


@pytest.fixture(scope="session")
def migrated_database() -> None:
    """Create the test database if needed and rebuild its tables from the migrations."""
    url = make_url(TEST_DATABASE_URL)
    server = url.set(drivername="postgresql", database="postgres")

    with psycopg.connect(
        server.render_as_string(hide_password=False), autocommit=True
    ) as connection:
        exists = connection.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s", (url.database,)
        ).fetchone()
        if not exists:
            connection.execute(
                sql.SQL("CREATE DATABASE {}").format(sql.Identifier(url.database))
            )

    config = Config("alembic.ini")
    command.downgrade(config, "base")
    command.upgrade(config, "head")


@pytest.fixture
def db(migrated_database: None) -> Iterator[Session]:
    """A database session whose changes are undone after each test."""
    with engine.connect() as connection:
        transaction = connection.begin()
        with Session(
            bind=connection, join_transaction_mode="create_savepoint"
        ) as session:
            yield session
        transaction.rollback()
