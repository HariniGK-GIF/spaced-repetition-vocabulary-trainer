"""create words table

Revision ID: acbcd3a40321
Revises:
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = 'acbcd3a40321'
down_revision: Union[str, Sequence[str], None] = None
branch_labels = None
depends_on = None


def upgrade() -> None:

    # Fix reviews table using SQLite batch operations
    with op.batch_alter_table('reviews') as batch_op:

        batch_op.alter_column(
            'word_id',
            existing_type=sa.INTEGER(),
            nullable=False
        )

        batch_op.drop_column('reviewed_at')

    # Update words table while preserving existing records
    with op.batch_alter_table('words') as batch_op:

        batch_op.alter_column(
            'meaning',
            new_column_name='definition',
            existing_type=sa.String(),
            existing_nullable=False
        )

        batch_op.alter_column(
            'ease_factor',
            new_column_name='easiness_factor',
            existing_type=sa.Float(),
            existing_nullable=True
        )

        batch_op.alter_column(
            'repetitions',
            new_column_name='repetition',
            existing_type=sa.Integer(),
            existing_nullable=True
        )

        batch_op.add_column(
            sa.Column(
                'language',
                sa.String(),
                nullable=False,
                server_default='English'
            )
        )

        batch_op.add_column(
            sa.Column(
                'created_at',
                sa.DateTime(),
                nullable=True
            )
        )

        # Keep the old example column to preserve existing data.


def downgrade() -> None:

    with op.batch_alter_table('words') as batch_op:

        batch_op.drop_column('created_at')
        batch_op.drop_column('language')

        batch_op.alter_column(
            'definition',
            new_column_name='meaning',
            existing_type=sa.String(),
            existing_nullable=False
        )

        batch_op.alter_column(
            'easiness_factor',
            new_column_name='ease_factor',
            existing_type=sa.Float(),
            existing_nullable=True
        )

        batch_op.alter_column(
            'repetition',
            new_column_name='repetitions',
            existing_type=sa.Integer(),
            existing_nullable=True
        )

    with op.batch_alter_table('reviews') as batch_op:

        batch_op.add_column(
            sa.Column('reviewed_at', sa.DateTime(), nullable=True)
        )

        batch_op.alter_column(
            'word_id',
            existing_type=sa.INTEGER(),
            nullable=True
        )