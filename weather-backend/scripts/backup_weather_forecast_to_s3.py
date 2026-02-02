import os
import json
import gzip
import sys
from datetime import date, datetime, timedelta
from typing import List

# ให้ import module หลักได้
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import boto3
from sqlalchemy.orm import Session
from database import SessionLocal
from model import weather_forecast

# ===============================
# CONFIG
# ===============================
AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")
CHUNK_SIZE = 1000

s3 = boto3.client("s3", region_name=AWS_REGION)

# ===============================
# BACKUP FUNCTION
# ===============================
def backup_weather_forecast_by_date(target_date: date):
    print(f"[INFO] Start backup weather_forecast for {target_date}")

    db: Session = SessionLocal()

    start_dt = datetime.combine(target_date, datetime.min.time())
    end_dt = start_dt + timedelta(days=1)

    offset = 0
    all_data: List[dict] = []

    while True:
        records = (
            db.query(weather_forecast)
            .filter(
                weather_forecast.forecast_time >= start_dt,
                weather_forecast.forecast_time < end_dt,
            )
            .order_by(weather_forecast.forecast_time)
            .limit(CHUNK_SIZE)
            .offset(offset)
            .all()
        )

        if not records:
            break

        for r in records:
            all_data.append({
                "station_id": r.station_id,
                "recorded": r.recorded.isoformat() if r.recorded else None,
                "forecast_time": r.forecast_time.isoformat(),
                "air_temp": r.air_temp,
                "humidity": r.humidity,
                "air_pressure": r.air_pressure,
                "rainfall": r.rainfall,
                "wind_speed": r.wind_speed,
                "wind_direction": r.wind_direction,
                "wind_direction_num": r.wind_direction_num,
                "light_lux": r.light_lux,
            })

        offset += CHUNK_SIZE

    if not all_data:
        print(f"[INFO] No weather_forecast data for {target_date}")
        return

    # ===============================
    # JSON + GZIP
    # ===============================
    json_bytes = json.dumps(
        all_data,
        ensure_ascii=False,
        indent=2
    ).encode("utf-8")

    gz_buffer = gzip.compress(json_bytes)

    # ===============================
    # S3 PATH
    # ===============================
    s3_key = (
        f"weather_forecast/"
        f"{target_date.year:04d}/"
        f"{target_date.month:02d}/"
        f"{target_date.day:02d}/"
        f"weather_forecast.json.gz"
    )

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=s3_key,
        Body=gz_buffer,
        ContentType="application/json",
        ContentEncoding="gzip"
    )

    print(f"✅ Backup completed: s3://{S3_BUCKET}/{s3_key}")
    print(f"📦 Total records: {len(all_data)}")


# ===============================
# MAIN
# ===============================
if __name__ == "__main__":
    # 🔁 เปลี่ยนวันที่ตรงนี้
    target_date = date(2025, 12, 1)
    backup_weather_forecast_by_date(target_date)
