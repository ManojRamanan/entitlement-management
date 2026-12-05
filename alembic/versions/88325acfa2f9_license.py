"""license

Revision ID: 88325acfa2f9
Revises: 91075208693f
Create Date: 2026-12-04 19:45:28.213507

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '88325acfa2f9'
down_revision: Union[str, Sequence[str], None] = '91075208693f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "license",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("licenseKey", sa.String, index=True),
        sa.Column("entitlementId", sa.Integer, sa.ForeignKey("entitlement.id"), index=True)
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("license")
