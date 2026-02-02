from datetime import datetime
from sqlalchemy.orm import Session
from model import weather_db
import random


def generate_weather(db: Session, station_id: int):
    record = weather_db(
        station_id=station_id,
        recorded=datetime.utcnow(),
        air_temp=round(random.uniform(25, 35), 2),
        humidity=round(random.uniform(40, 80), 2),
        air_pressure=round(random.uniform(1008, 1018), 2),
        rainfall=round(random.uniform(0, 5), 2),
        wind_speed=round(random.uniform(0.5, 5), 2),
        wind_direction="NE",
        wind_direction_num=random.uniform(0, 360),
        light_lux=random.uniform(500, 20000),
        solar_temp=round(random.uniform(30, 50), 2)
    )
    db.add(record)
    db.commit()

    print("✅ Weather data inserted into weather_db")
    