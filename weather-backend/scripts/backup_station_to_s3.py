import os
import json
import sys
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import boto3
from sqlalchemy.orm import Session
from database import SessionLocal
from model import station

AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")

s3 = boto3.client("s3", region_name=AWS_REGION)


def backup_station_table():
    db: Session = SessionLocal()
    try:
        stations = db.query(station).all()

        if not stations:
            print("No station data found")
            return

        data = []
        for s in stations:
            data.append({
                "station_id": s.station_id,
                "station_name": s.station_name,
                "latitude": s.latitude,
                "longitude": s.longitude,
                "installed_date": s.installed_date.isoformat()
            })

        now = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        s3_key = f"station/station_backup_{now}.json"

        s3.put_object(
            Bucket=S3_BUCKET,
            Key=s3_key,
            Body=json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"),
            ContentType="application/json"
        )

        print(f"✅ Station backup uploaded → {s3_key}")

    finally:
        db.close()


if __name__ == "__main__":
    backup_station_table()
