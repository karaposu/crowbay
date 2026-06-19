"""settlement backend: payments.amount float -> exact numeric

Revision ID: e4b9a1c7f2d3
Revises: 5314f15824cf
Create Date: 2026-06-19 13-55-00.000000

Launchable-MVP step 1. Money amounts move from float to exact Numeric(30, 9)
so the money loop carries no float rounding (the exactly-once settlement,
step 4, relies on exact arithmetic). The table is empty at this point, so the
type change is a clean alter. No SETTLEMENT_BACKEND column is added — that flag
lives in config (env), not the schema.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'e4b9a1c7f2d3'
down_revision: Union[str, Sequence[str], None] = '5314f15824cf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table('payments', schema=None) as batch_op:
        batch_op.alter_column(
            'amount',
            existing_type=sa.Float(),
            type_=sa.Numeric(precision=30, scale=9),
            existing_nullable=False,
        )


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('payments', schema=None) as batch_op:
        batch_op.alter_column(
            'amount',
            existing_type=sa.Numeric(precision=30, scale=9),
            type_=sa.Float(),
            existing_nullable=False,
        )
