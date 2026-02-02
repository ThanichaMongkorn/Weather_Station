from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from slowapi import Limiter

from core.deps import get_db
from core.rate_limit import limiter
from model import pv_prediction
from schema import pv_predictioncreate, pv_predictionResponse

router = APIRouter()
limiter = limiter


@router.post("", response_model=pv_predictionResponse)
@limiter.limit("10/minute")
def create_pv_prediction(
    request: Request,
    payload: pv_predictioncreate,
    db: Session = Depends(get_db)
):
    # กันข้อมูลซ้ำ (station_id + forecast_time)
    existing = db.query(pv_prediction).filter_by(
        station_id=payload.station_id,
        forecast_time=payload.forecast_time
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="PV prediction already exists for this station and forecast_time"
        )

    row = pv_prediction(**payload.dict())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

@router.get("", response_model=list[pv_predictionResponse])
@limiter.limit("30/minute")
def get_pv_predictions(
    request: Request,
    station_id: int,
    db: Session = Depends(get_db)
):
    return db.query(pv_prediction).filter_by(station_id=station_id).all()
