"""change employee_role to password in authorities

Revision ID: 291e47a9b537
Revises: efe47f558037
Create Date: 2026-02-02 20:57:14.170229

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '291e47a9b537'
down_revision: Union[str, Sequence[str], None] = 'efe47f558037'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

from alembic import op
import sqlalchemy as sa

def upgrade():
    op.add_column(
        'authorities',
        sa.Column('password', sa.String(length=255), nullable=True)
    )

    op.drop_column('authorities', 'employee_role')



def downgrade():
    op.add_column(
        'authorities',
        sa.Column('employee_role', sa.String(length=255))
    )

    op.drop_column('authorities', 'password')
