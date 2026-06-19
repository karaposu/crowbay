"""user_proof_blobs (encrypted KYC proof bytes)

Revision ID: f1c2b3a4d5e6
Revises: e4b9a1c7f2d3
Create Date: 2026-06-19 20-30-00.000000

Proof Uploading R1 (the durable encryptable blob layer). A parallel blob table
for attribute-proof bytes, separate from proof_blobs (task recordings) so KYC
bytes carry their own encryption + retention policy. The `data` column holds
Fernet ciphertext (services/crypto.py); a UserProof references a row by its id.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'f1c2b3a4d5e6'
down_revision: Union[str, Sequence[str], None] = 'e4b9a1c7f2d3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'user_proof_blobs',
        sa.Column('id', sa.String(length=64), nullable=False),
        sa.Column('data', sa.LargeBinary(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint('id', name=op.f('pk_user_proof_blobs')),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('user_proof_blobs')
