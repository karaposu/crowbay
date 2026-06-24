"""add user.language

Revision ID: d92bda79f93b
Revises: f6a7b8c9d0e1
Create Date: 2026-06-24 12:16:46.539932

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd92bda79f93b'
down_revision: Union[str, Sequence[str], None] = 'f6a7b8c9d0e1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Only the user.language column. (Autogenerate also surfaced an unrelated
    # tasks/clarifier_run_id FK diff — that's pre-existing dev-DB drift, left
    # untouched here so this migration does exactly one thing.)
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.add_column(sa.Column('language', sa.String(length=8), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.drop_column('language')
