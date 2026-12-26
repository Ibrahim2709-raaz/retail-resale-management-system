from alembic.config import Config

from alembic import command


def test_migrations_match_the_models(migrated_database: None) -> None:
    """Fails if a model changes without a migration."""
    command.check(Config("alembic.ini"))
