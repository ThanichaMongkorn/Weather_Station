"""add wind_direction_num to weather_forecast

Revision ID: efe47f558037
Revises: 8be91d3cc72d
Create Date: 2026-01-13 22:31:57.400608

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'efe47f558037'
down_revision: Union[str, Sequence[str], None] = '8be91d3cc72d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    op.add_column(
        "weather_forecast",
        sa.Column("wind_direction_num", sa.Float(), nullable=True)
    )

def downgrade():
    op.drop_column("weather_forecast", "wind_direction_num")