"""default user timestamps

Revision ID: c41d7e92ab05
Revises: ba37245f4fe3
Create Date: 2026-12-25 22:40:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'c41d7e92ab05'
down_revision: str | Sequence[str] | None = 'ba37245f4fe3'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column('users', 'created_at', server_default=sa.func.now())
    op.alter_column('users', 'updated_at', server_default=sa.func.now())


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column('users', 'updated_at', server_default=None)
    op.alter_column('users', 'created_at', server_default=None)
