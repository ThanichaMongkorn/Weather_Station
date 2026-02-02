import json
import os
from datetime import datetime

import boto3
from sqlalchemy.orm import Session

from models.station import Station


AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")

s3 = boto3.client("s3", region_name=AWS_REGION)


def station_to_dict(station: Station) -> dict:
    return {
        "id": station.id,
        "station_name": station.station_name,
        "latitude": station.latitude,
        "longitude": station.longitude,
        "created_at": station.created_at.isoformat() if station.created_at else None,
    }


def backup_station(db: Session) -> str:
    stations = db.query(Station).all()

    if not stations:
        raise ValueError("No station data found")

    data = [station_to_dict(s) for s in stations]

    now = datetime.utcnow()
    s3_key = (
        f"station/{now.strftime('%Y/%m')}/"
        f"station_{now.strftime('%Y%m%d_%H%M%S')}.json"
    )

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=s3_key,
        Body=json.dumps(data, ensure_ascii=False, indent=2),
        ContentType="application/json",
    )

    return s3_key
