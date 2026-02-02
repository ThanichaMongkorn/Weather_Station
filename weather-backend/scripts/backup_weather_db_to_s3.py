import os
import json
import sys
from datetime import date, datetime

# ให้ import project ได้
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import boto3
from sqlalchemy.orm import Session
from database import SessionLocal
from model import weather_db

# ---------- CONFIG ----------
AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")

s3 = boto3.client("s3", region_name=AWS_REGION)

# ---------- DB ----------
db: Session = SessionLocal()


def backup_weather_db_by_date(target_date: date):
    records = (
        db.query(weather_db)
        .filter(weather_db.recorded >= datetime.combine(target_date, datetime.min.time()))
        .filter(weather_db.recorded <= datetime.combine(target_date, datetime.max.time()))
        .all()
    )

    if not records:
        print(f"No weather_db data for {target_date}")
        return

    data = []
    for r in records:
        data.append({
            "station_id": r.station_id,
            "recorded": r.recorded.isoformat(),
            "air_temp": r.air_temp,
            "humidity": r.humidity,
            "air_pressure": r.air_pressure,
            "rainfall": r.rainfall,
            "wind_speed": r.wind_speed,
            "wind_direction": r.wind_direction,
            "wind_direction_num": r.wind_direction_num,
            "light_lux": r.light_lux,
            "solar_temp": r.solar_temp
        })

    json_data = json.dumps(data, ensure_ascii=False, indent=2)

    s3_key = (
        f"weather_db/"
        f"year={target_date.year}/"
        f"month={target_date.month:02d}/"
        f"day={target_date.day:02d}/"
        f"weather_db_{target_date.isoformat()}.json"
    )

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=s3_key,
        Body=json_data.encode("utf-8"),
        ContentType="application/json"
    )

    print(f"✅ weather_db backup uploaded: {s3_key}")


if __name__ == "__main__":
    target_date = date.today()

    if len(sys.argv) == 2:
        target_date = date.fromisoformat(sys.argv[1])

    backup_weather_db_by_date(target_date)
