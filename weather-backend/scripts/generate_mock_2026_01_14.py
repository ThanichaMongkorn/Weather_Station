from datetime import datetime, timedelta
import os
import sys
from sqlalchemy.orm import Session
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from database import SessionLocal
from model import weather_db, weather_forecast

STATION_ID = 1
TARGET_DATE = datetime(2026, 1, 14)

def generate_weather_db(db: Session):
    print("[MOCK] Generating weather_db...")

    for hour in range(24):
        ts = TARGET_DATE + timedelta(hours=hour)

        record = weather_db(
            station_id=STATION_ID,
            recorded=ts,
            air_temp=24 + hour * 0.3,           # อุณหภูมิขึ้นตามเวลา
            humidity=80 - hour * 0.8,           # ความชื้นลด
            air_pressure=1012 + hour * 0.1,
            rainfall=0.0,
            wind_speed=2 + hour * 0.1,
            wind_direction="NE",
            wind_direction_num=45,
            light_lux=0 if hour < 6 or hour > 18 else 50000,
            solar_temp=25 + hour * 0.4,
        )

        db.add(record)

    db.commit()
    print("✅ weather_db mock completed")


def generate_weather_forecast(db: Session):
    print("[MOCK] Generating weather_forecast...")

    base_time = TARGET_DATE

    for hour in range(24):
        forecast_time = base_time + timedelta(hours=hour)

        forecast = weather_forecast(
            station_id=STATION_ID,
            recorded=base_time,
            forecast_time=forecast_time,
            air_temp=25 + hour * 0.25,
            humidity=75 - hour * 0.7,
            air_pressure=1010 + hour * 0.15,
            rainfall=0.0,
            wind_speed=2.5 + hour * 0.1,
            wind_direction="NE",
            wind_direction_num=45,
            light_lux=0 if hour < 6 or hour > 18 else 52000,
        )

        db.add(forecast)

    db.commit()
    print("✅ weather_forecast mock completed")


if __name__ == "__main__":
    db: Session = SessionLocal()

    generate_weather_db(db)
    generate_weather_forecast(db)

    db.close()

    print("🎉 MOCK DATA FOR 2026-01-15 CREATED SUCCESSFULLY")
