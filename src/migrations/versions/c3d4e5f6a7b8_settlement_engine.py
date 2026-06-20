"""settlement engine: settlements table + tasks.commission_rate

Revision ID: c3d4e5f6a7b8
Revises: a7b8c9d0e1f2
Create Date: 2026-06-20 14-30-00.000000

The exactly-once settlement engine (launchable-MVP step 4). `settlements` is the
per-jump settlement record — the UNIQUE index on jump_id is the database-level
exactly-once guarantee (one settlement per jump, ever; payout OR refund, never
both, never twice). tasks.commission_rate stamps the off-the-top rate at funding
so a later COMMISSION_RATE change applies only to NEW tasks.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'c3d4e5f6a7b8'
down_revision: Union[str, Sequence[str], None] = 'a7b8c9d0e1f2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'settlements',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('jump_id', sa.Integer(), nullable=False),
        sa.Column('task_id', sa.Integer(), nullable=False),
        sa.Column('outcome', sa.String(length=20), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(['jump_id'], ['jumps.id'], ),
        sa.ForeignKeyConstraint(['task_id'], ['tasks.id'], ),
        sa.PrimaryKeyConstraint('id'),
    )
    # UNIQUE — the exactly-once guarantee (matches Column(unique=True, index=True)).
    op.create_index(op.f('ix_settlements_jump_id'), 'settlements', ['jump_id'], unique=True)
    op.create_index(op.f('ix_settlements_task_id'), 'settlements', ['task_id'], unique=False)
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column('commission_rate', sa.Numeric(precision=30, scale=9), nullable=True)
        )


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.drop_column('commission_rate')
    op.drop_index(op.f('ix_settlements_task_id'), table_name='settlements')
    op.drop_index(op.f('ix_settlements_jump_id'), table_name='settlements')
    op.drop_table('settlements')
