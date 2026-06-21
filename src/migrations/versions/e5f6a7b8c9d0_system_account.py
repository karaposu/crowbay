"""users.is_system: the reserved platform account (G3)

Revision ID: e5f6a7b8c9d0
Revises: d4e5f6a7b8c9
Create Date: 2026-06-21 16-40-00.000000

The reserved PLATFORM account (G3 — the system wallet as a real entity). is_system
flags the single reserved user that holds the commission reserve (each settled
commission credits it via COMMISSION_CREDIT) and is the dispute-loss counterparty.
Its per-coin balance IS the platform reserve — a real account position, not a derived
Σ COMMISSION. The row itself is get-or-created lazily by services.system_account
(backstopped by the unique email), so this migration only adds the column.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'e5f6a7b8c9d0'
down_revision: Union[str, Sequence[str], None] = 'd4e5f6a7b8c9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column('is_system', sa.Boolean(), nullable=False, server_default=sa.false())
        )


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.drop_column('is_system')
