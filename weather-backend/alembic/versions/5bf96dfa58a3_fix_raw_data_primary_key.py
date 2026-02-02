"""Fix raw_data primary key

Revision ID: 5bf96dfa58a3
Revises: 929dfc2ce21f
Create Date: 2026-01-11 17:24:32.830050

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5bf96dfa58a3'
down_revision: Union[str, Sequence[str], None] = '929dfc2ce21f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # drop PK เก่า
    op.drop_constraint('raw_data_pkey', 'raw_data', type_='primary')
    
    # สร้าง PK ใหม่แบบ composite (station_id, timestamp)
    op.create_primary_key('raw_data_pkey', 'raw_data', ['station_id', 'timestamp'])

def downgrade():
    # ถ้าต้อง rollback กลับเป็น station_id เดียว
    op.drop_constraint('raw_data_pkey', 'raw_data', type_='primary')
    op.create_primary_key('raw_data_pkey', 'raw_data', ['station_id'])