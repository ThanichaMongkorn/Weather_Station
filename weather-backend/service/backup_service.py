import json
import boto3
from sqlalchemy.orm import Session
from model import station
from datetime import datetime
import os

AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")

s3 = boto3.client("s3", region_name=AWS_REGION)


def backup_station_table(db: Session):
    stations = db.query(station).all()

    data = []
    for s in stations:
        data.append({
            "station_id": s.station_id,
            "station_name": s.station_name,
            "latitude": s.latitude,
            "longitude": s.longitude,
            "installed_date": s.installed_date.isoformat()
        })

    backup_date = datetime.utcnow().strftime("%Y-%m-%d")
    s3_key = f"station/{backup_date}.json"

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=s3_key,
        Body=json.dumps(data, ensure_ascii=False, indent=2),
        ContentType="application/json"
    )

    return {
        "table": "station",
        "rows": len(data),
        "s3_key": s3_key
    }