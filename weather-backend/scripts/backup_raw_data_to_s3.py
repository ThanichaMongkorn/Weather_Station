import os
import sys
import json
from datetime import datetime, timedelta, date

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import boto3
from sqlalchemy.orm import Session
from sqlalchemy import and_

from database import SessionLocal
from model import raw_data

# ---------- CONFIG ----------
AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")
BATCH_SIZE = 1000

s3 = boto3.client("s3", region_name=AWS_REGION)


def serialize_row(r):
    """
    Serialize raw_data row -> JSON
    """
    return {
        "station_id": r.station_id,
        "timestamp": r.timestamp.isoformat() if r.timestamp else None,
        "pv_unit": r.pv_unit,
    }


def backup_raw_data(target_date: date):
    print(f"[INFO] Start backup raw_data for {target_date}")

    db: Session = SessionLocal()

    start_dt = datetime.combine(target_date, datetime.min.time())
    end_dt = start_dt + timedelta(days=1)

    offset = 0
    all_data = []

    while True:
        records = (
            db.query(raw_data)
            .filter(
                and_(
                    raw_data.timestamp >= start_dt,   # ✅ แก้จาก recorded
                    raw_data.timestamp < end_dt,
                )
            )
            .order_by(raw_data.timestamp)
            .limit(BATCH_SIZE)
            .offset(offset)
            .all()
        )

        if not records:
            break

        for r in records:
            all_data.append(serialize_row(r))

        offset += BATCH_SIZE

    if not all_data:
        print(f"[INFO] No raw_data data for {target_date}")
        return

    # ---------- S3 PATH ----------
    now_str = datetime.utcnow().strftime("%H%M%S")
    s3_key = (
        f"raw_data/"
        f"year={target_date.year}/"
        f"month={target_date.month:02d}/"
        f"day={target_date.day:02d}/"
        f"raw_data_{target_date}_{now_str}.json"
    )

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=s3_key,
        Body=json.dumps(all_data, ensure_ascii=False, indent=2).encode("utf-8"),
        ContentType="application/json",
    )

    print(f"[✅ Backup success] Uploaded raw_data to s3://{S3_BUCKET}/{s3_key}")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        target_date = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
    else:
        target_date = date.today()

    backup_raw_data(target_date)
