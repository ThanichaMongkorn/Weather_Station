import os
import sys
import json
import gzip
from datetime import datetime, date, timedelta, timezone

import boto3
from sqlalchemy.orm import Session

# ทำให้ import project ได้
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from database import SessionLocal
from model import pv_prediction

# ======================
# CONFIG
# ======================
AWS_REGION = os.getenv("AWS_REGION", "ap-southeast-1")
S3_BUCKET = os.getenv("S3_BUCKET_NAME")

BATCH_SIZE = 1000  # รองรับข้อมูลจำนวนมาก

s3 = boto3.client("s3", region_name=AWS_REGION)


# ======================
# MAIN BACKUP FUNCTION
# ======================
def backup_pv_prediction_to_s3(target_date: date):
    print(f"[INFO] Start backup pv_prediction for {target_date}")

    db: Session = SessionLocal()

    start_dt = datetime.combine(target_date, datetime.min.time())
    end_dt = start_dt + timedelta(days=1)

    offset = 0
    total_rows = 0
    all_data = []

    while True:
        records = (
            db.query(pv_prediction)
            .filter(
                pv_prediction.forecast_time >= start_dt,
                pv_prediction.forecast_time < end_dt,
            )
            .order_by(pv_prediction.forecast_time)
            .limit(BATCH_SIZE)
            .offset(offset)
            .all()
        )

        if not records:
            break

        for r in records:
            all_data.append({
                "station_id": r.station_id,
                "forecast_time": r.forecast_time.isoformat(),
                "pv_output": float(r.pv_output),
            })

        total_rows += len(records)
        offset += BATCH_SIZE

    db.close()

    if not all_data:
        print(f"[INFO] No pv_prediction data for {target_date}")
        return

    # ======================
    # BUILD S3 PATH
    # ======================
    now_utc = datetime.now(timezone.utc)
    timestamp_str = now_utc.strftime("%Y%m%d_%H%M%S")

    s3_key = (
        f"pv_prediction/"
        f"{target_date.year}/"
        f"{target_date.month:02d}/"
        f"{target_date.day:02d}/"
        f"pv_prediction_{timestamp_str}.json.gz"
    )

    # ======================
    # COMPRESS + UPLOAD
    # ======================
    json_bytes = json.dumps(
        all_data,
        ensure_ascii=False,
        indent=2
    ).encode("utf-8")

    compressed = gzip.compress(json_bytes)

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=s3_key,
        Body=compressed,
        ContentType="application/json",
        ContentEncoding="gzip",
    )

    print(f"✅ Backup success")
    print(f"   Rows      : {total_rows}")
    print(f"   S3 Bucket : {S3_BUCKET}")
    print(f"   S3 Key    : {s3_key}")


# ======================
# CLI ENTRY
# ======================
if __name__ == "__main__":
    """
    ใช้งาน:
    python scripts/backup_pv_prediction_to_s3.py 2025-12-01

    ถ้าไม่ใส่วันที่ → default = yesterday
    """

    if len(sys.argv) >= 2:
        target_date = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
    else:
        target_date = date.today() - timedelta(days=1)

    backup_pv_prediction_to_s3(target_date)
