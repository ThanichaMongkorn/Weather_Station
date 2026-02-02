"""create weather_forecast table

Revision ID: 8be91d3cc72d
Revises: 5bf96dfa58a3
Create Date: 2026-01-13 22:12:00.862099

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8be91d3cc72d'
down_revision: Union[str, Sequence[str], None] = '5bf96dfa58a3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table(
        "weather_forecast",
        sa.Column("station_id", sa.Integer(), nullable=False),
        sa.Column("forecast_time", sa.DateTime(), nullable=False),
        sa.Column("recorded", sa.DateTime(), nullable=True),
        sa.Column("air_temp", sa.Float(), nullable=True),
        sa.Column("humidity", sa.Float(), nullable=True),
        sa.Column("air_pressure", sa.Float(), nullable=True),
        sa.Column("rainfall", sa.Float(), nullable=True),
        sa.Column("wind_speed", sa.Float(), nullable=True),
        sa.Column("wind_direction", sa.String(), nullable=True),
        sa.Column("light_lux", sa.Float(), nullable=True),
        sa.PrimaryKeyConstraint("station_id", "forecast_time"),
        sa.ForeignKeyConstraint(
            ["station_id"],
            ["station.station_id"],
            ondelete="CASCADE"
        )
    )


def downgrade():
    op.drop_table("weather_forecast")