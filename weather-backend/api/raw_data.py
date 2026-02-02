from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date, datetime, timedelta

from core.deps import get_db
from service.raw_data_service import fetch_and_save_raw_data
from model import raw_data
from schema import RawDataResponse

router = APIRouter(prefix="/raw_data", tags=["Raw Data"])



STATION_MAP = {
    "อาคารเรียนและปฏิบัติการคณะวิศวกรรมศาสตร์ (อาคาร30ปี)": 1
}

@router.post("/raw-data/import")
async def import_raw_data(target_date: date, db: Session = Depends(get_db)):
    return await fetch_and_save_raw_data(target_date=target_date,db=db)

@router.get("", response_model=list[RawDataResponse])
async def get_raw_data(
    station_id: int = Query(..., description="Station ID"),
    target_date: date = Query(..., description="YYYY-MM-DD"),
    db: Session = Depends(get_db)
):
    # 1️⃣ หา building_name
    building_name = next(
        (k for k, v in STATION_MAP.items() if v == station_id),
        None
    )
    if not building_name:
        raise HTTPException(status_code=400, detail="Station ID ไม่ตรงกับตึกที่กำหนด")

    # 2️⃣ คุมช่วงเวลาแบบชัดเจน
    start_dt = datetime.combine(target_date, datetime.min.time())
    end_dt = start_dt + timedelta(days=1)

    # 3️⃣ query ครั้งแรก
    existing = (
        db.query(raw_data)
        .filter(
            raw_data.station_id == station_id,
            raw_data.timestamp >= start_dt,
            raw_data.timestamp < end_dt
        )
        .order_by(raw_data.timestamp)
        .all()
    )

    # 4️⃣ ถ้าไม่มี → fetch แล้ว query ใหม่ (แบบเดิม!)
    if not existing:
        await fetch_and_save_raw_data(
            db=db,
            station_id=station_id,
            target_date=target_date,
            building_name=building_name
        )

        existing = (
            db.query(raw_data)
            .filter(
                raw_data.station_id == station_id,
                raw_data.timestamp >= start_dt,
                raw_data.timestamp < end_dt
            )
            .order_by(raw_data.timestamp)
            .all()
        )

    return existing
