from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from model import weather_forecast
import random


def generate_weather_forecast(db: Session, station_id: int):
    forecast_time = datetime.utcnow() + timedelta(hours=1)

    forecast = weather_forecast(
        station_id=station_id,
        recorded=datetime.utcnow(),
        forecast_time=forecast_time,
        air_temp=random.uniform(26, 34),
        humidity=random.uniform(40, 75),
        air_pressure=random.uniform(1008, 1018),
        rainfall=random.uniform(0, 3),
        wind_speed=random.uniform(1, 6),
        wind_direction="NE",
        wind_direction_num=random.uniform(0, 360),
        light_lux=random.uniform(500, 20000),
    )

    db.add(forecast)
    db.commit()

    print("✅ Weather forecast inserted into weather_forecast")
