"""Create phone number for user column

Revision ID: 77d1d7b38d30
Revises: e86134eb0d15
Create Date: 2026-12-03 15:45:07.653504

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '77d1d7b38d30'
down_revision: Union[str, Sequence[str], None] = 'e86134eb0d15'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
