# service/raw_data_service.py
import httpx
from datetime import datetime, timedelta, date, timezone
from sqlalchemy.orm import Session
from model import raw_data

EXTERNAL_API_BASE = "http://202.28.244.34:9901"
TARGET_PPA_NAME = "PPA-Q"
TARGET_METER_ID = "TCMU-SSQ07"
STATION_ID = 1


async def fetch_and_save_raw_data(
    target_date: date,
    db: Session
):
    """
    - Fetch external API (รายเดือน)
    - คัดเฉพาะข้อมูลของ target_date (UTC)
    - บันทึก timestamp เป็น UTC
    """

    year = target_date.year
    month = target_date.month

    # ✅ สร้างช่วงวันใน UTC
    start_utc = datetime.combine(
        target_date, datetime.min.time(), tzinfo=timezone.utc
    )
    end_utc = start_utc + timedelta(days=1)

    async with httpx.AsyncClient(timeout=30) as client:
        res = await client.get(
            f"{EXTERNAL_API_BASE}/billing/unit",
            params={"year": year, "month": month}
        )
        res.raise_for_status()

    ppa_list = res.json().get("ppa_data", [])

    inserted = 0
    skipped = 0

    for ppa in ppa_list:
        if ppa.get("ppa_name") != TARGET_PPA_NAME:
            continue

        for meter in ppa.get("power_meter_data", []):
            if meter.get("meter_id") != TARGET_METER_ID:
                continue

            for item in meter.get("raw_data", []):
                # ✅ แปลง timestamp เป็น UTC (ห้ามลบ tzinfo)
                ts_utc = datetime.fromisoformat(
                    item["timestamp"].replace("Z", "+00:00")
                ).astimezone(timezone.utc)

                # ✅ filter เฉพาะวันนั้นจริง ๆ
                if not (start_utc <= ts_utc < end_utc):
                    continue

                unit = item.get("unit")
                if unit is None:
                    skipped += 1
                    continue

                db.merge(
                    raw_data(
                        station_id=STATION_ID,
                        timestamp=ts_utc,   # ✅ เก็บเป็น UTC
                        pv_unit=unit
                    )
                )
                inserted += 1

    db.commit()

    return {
        "status": "success",
        "target_date": str(target_date),
        "inserted_rows": inserted,
        "skipped_rows": skipped
    }
