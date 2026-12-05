"""add users table

Revision ID: 91075208693f
Revises: 
Create Date: 2026-12-03 21:37:28.572545

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '91075208693f'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "entitlement",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("orderNumber", sa.String, index=True)
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("entitlement")
