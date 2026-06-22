"""users.role: the staff role-authority backend (EXPAND)

Revision ID: f6a7b8c9d0e1
Revises: e5f6a7b8c9d0
Create Date: 2026-06-21 22-20-00.000000

The deferred role-authority backend, EXPAND phase (Phase 1): a single nullable
staff role on the User (the money-sensitivity diamond — admin/operator/moderator;
NULL = non-staff). services.capabilities.capabilities_for() re-sources from it
(the single swap-point, one caller: /auth/me); the money-path gates are UNTOUCHED
(they read OPERATOR_USER_IDS directly until Phase 2 / MIGRATE). The backfill
(OPERATOR_USER_IDS -> role=admin) is config-dependent and runs in code
(services.capabilities.backfill_roles_from_operator_ids), so this migration only
adds the column; the break-glass fallback preserves access if the backfill never
runs. Design: devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/finding.md
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'f6a7b8c9d0e1'
down_revision: Union[str, Sequence[str], None] = 'e5f6a7b8c9d0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.add_column(sa.Column('role', sa.String(length=20), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.drop_column('role')
