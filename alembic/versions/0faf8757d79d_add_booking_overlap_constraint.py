"""add booking overlap constraint

Revision ID: 0faf8757d79d
Revises: a3dc6fae12e6
Create Date: 2026-10-01 00:14:03.926596

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '0faf8757d79d'
down_revision: Union[str, Sequence[str], None] = 'a3dc6fae12e6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist")
    op.execute(
        """ALTER TABLE bookings
        ADD CONSTRAINT booking_no_overlap
        EXCLUDE USING gist
        (
            resource_id WITH =,
            tstzrange(start_time, end_time) WITH &&
        )"""
    )                     
                                
def downgrade() -> None:
    op.execute("ALTER TABLE bookings " \
    "DROP CONSTRAINT booking_no_overlap")
