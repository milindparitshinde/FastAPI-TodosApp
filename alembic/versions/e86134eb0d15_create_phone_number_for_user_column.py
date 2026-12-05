"""Create phone number for user column

Revision ID: e86134eb0d15
Revises: 773ee3d061ad
Create Date: 2026-12-03 15:36:07.129078

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e86134eb0d15'
down_revision: Union[str, Sequence[str], None] = '773ee3d061ad'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
