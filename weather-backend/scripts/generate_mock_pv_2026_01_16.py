from datetime import datetime, timedelta
import os
import sys
from sqlalchemy.orm import Session
sys.path.append(os.path.dirname(os.path.dirname(__file__))) 
from database import SessionLocal
from model import pv_prediction

STATION_ID = 1
TARGET_DATE = datetime(2026, 1, 16)

def generate_pv_prediction(db: Session):
    print("[MOCK] Generating pv_prediction...")

    for hour in range(24):
        forecast_time = TARGET_DATE + timedelta(hours=hour)

        # กลางคืนไม่มีการผลิตไฟ
        if hour < 6 or hour > 18:
            pv_output = 0.0
        else:
            # รูปทรงโค้ง (peak ตอนเที่ยง)
            pv_output = round(
                max(0, -0.15 * (hour - 12) ** 2 + 8),
                2
            )

        record = pv_prediction(
            station_id=STATION_ID,
            forecast_time=forecast_time,
            pv_output=pv_output,
        )

        db.add(record)

    db.commit()
    print("✅ pv_prediction mock completed")


if __name__ == "__main__":
    db: Session = SessionLocal()
    generate_pv_prediction(db)
    db.close()

    print("🎉 MOCK pv_prediction FOR 2026-01-15 CREATED SUCCESSFULLY")
