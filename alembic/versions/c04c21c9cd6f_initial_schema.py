"""initial schema

Revision ID: c04c21c9cd6f
Revises: 
Create Date: 2026-09-17 17:39:21.002840

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



# revision identifiers, used by Alembic.
revision: str = 'c04c21c9cd6f'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table("users",
                    sa.Column("id", sa.INTEGER, primary_key=True),
                    sa.Column("name", sa.String(100), nullable=False),
                    sa.Column("email", sa.String(50), nullable=False, unique=True),
                    sa.Column("password_hash", sa.TEXT, nullable=False))
    op.create_table("resources",
                    sa.Column("id", sa.INTEGER, primary_key=True),
                    sa.Column("name", sa.String(100), nullable=False),
                    sa.Column("type", sa.String(100), nullable=False),
                    sa.Column("description", sa.String(300), nullable=True),
                    sa.Column("is_active", sa.BOOLEAN, nullable=False, server_default=sa.text("True")))
    op.create_table("bookings",
                    sa.Column("id", sa.INTEGER, primary_key=True),
                    sa.Column("user_id", sa.INTEGER, sa.ForeignKey("users.id")),
                    sa.Column("resource_id", sa.INTEGER, sa.ForeignKey("resources.id")),
                    sa.Column("start_time", sa.DateTime, nullable=False),
                    sa.Column("end_time", sa.DateTime, nullable=False))

def downgrade() -> None:
    op.drop_table("bookings")
    op.drop_table("resources")
    op.drop_table("users")
    