"""verification upload: UserProof blob locator + User kyc_consent_at

Revision ID: a7b8c9d0e1f2
Revises: f1c2b3a4d5e6
Create Date: 2026-06-19 20-45-00.000000

Proof Uploading R2 (the upload flow, backend half). UserProof now references its
bytes via storage_backend + locator (the encrypted UserProofBlob), like the task
Proof model — file_path becomes nullable (legacy/transient). users gains
kyc_consent_at (the consent gate). Both tables are empty, so the alters are clean.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'a7b8c9d0e1f2'
down_revision: Union[str, Sequence[str], None] = 'f1c2b3a4d5e6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    with op.batch_alter_table('user_proofs', schema=None) as batch_op:
        batch_op.alter_column('file_path', existing_type=sa.String(length=500), nullable=True)
        batch_op.add_column(sa.Column('storage_backend', sa.String(length=32), nullable=True))
        batch_op.add_column(sa.Column('locator', sa.String(length=64), nullable=True))
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.add_column(sa.Column('kyc_consent_at', sa.DateTime(timezone=True), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('users', schema=None) as batch_op:
        batch_op.drop_column('kyc_consent_at')
    with op.batch_alter_table('user_proofs', schema=None) as batch_op:
        batch_op.drop_column('locator')
        batch_op.drop_column('storage_backend')
        batch_op.alter_column('file_path', existing_type=sa.String(length=500), nullable=False)
