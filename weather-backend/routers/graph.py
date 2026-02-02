from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import date, datetime, timedelta

from core.deps import get_db
from service.graph_service import get_electric_current_graph
from service.raw_data_service import fetch_and_save_raw_data
from service.graph_service import get_weather_graph
from model import raw_data

router = APIRouter(prefix="/graph", tags=["Graph"])


@router.get("/electric-current")
async def electric_current_graph(
    station_id: int = Query(...),
    target_date: date = Query(...),
    db: Session = Depends(get_db),
):
    # 1️⃣ เช็คก่อนว่ามี raw_data ไหม
    start_dt = datetime.combine(target_date, datetime.min.time())
    end_dt = start_dt + timedelta(days=1)

    existing = (
        db.query(raw_data)
        .filter(
            raw_data.station_id == station_id,
            raw_data.timestamp >= start_dt,
            raw_data.timestamp < end_dt,
        )
        .first()
    )

    # 2️⃣ ถ้าไม่มี → fetch external API
    if not existing:
        await fetch_and_save_raw_data(
            target_date=target_date,
            db=db,
        )

    # 3️⃣ ค่อยไปสร้างกราฟ
    return get_electric_current_graph(
        db=db,
        station_id=station_id,
        target_date=target_date,
    )


@router.get("/weather")   # 👈 endpoint นี้ต้องมี
def weather_graph(
    station_id: int = Query(...),
    target_date: str = Query(...),
    metric: str = Query(...),
    db: Session = Depends(get_db),
):
    return get_weather_graph(
        db=db,
        station_id=station_id,
        target_date=target_date,
        metric=metric,
    )


# @router.get("/graph/electric-current")
# def electric_current_graph(
#     station_id: int,
#     target_date: str,
#     db: Session = Depends(get_db),
# ):
#     return get_electric_current_graph(
#         db=db,
#         station_id=station_id,
#         target_date=target_date,
#     )