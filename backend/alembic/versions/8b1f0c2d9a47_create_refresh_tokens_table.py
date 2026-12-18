"""create refresh_tokens table (4c026c14b72f was generated empty)

Revision ID: 8b1f0c2d9a47
Revises: 4c026c14b72f
"""
from alembic import op
import sqlalchemy as sa


revision = "8b1f0c2d9a47"
down_revision = "4c026c14b72f"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Skip databases where the table was already created another way
    if sa.inspect(op.get_bind()).has_table("refresh_tokens"):
        return
    op.create_table(
        "refresh_tokens",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("token", sa.String(length=255), nullable=False),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("is_revoked", sa.Boolean(), nullable=False),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_refresh_tokens_id", "refresh_tokens", ["id"])
    op.create_index("ix_refresh_tokens_token", "refresh_tokens", ["token"], unique=True)
    op.create_index("ix_refresh_tokens_user_id", "refresh_tokens", ["user_id"])


def downgrade() -> None:
    op.drop_table("refresh_tokens")
