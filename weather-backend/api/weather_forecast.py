from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date

from core.deps import get_db
from core.rate_limit import limiter
from model import weather_forecast
from schema import weather_forecastcreate, weather_forecastResponse

router = APIRouter(prefix="/weather_forecast", tags=["Weather Forecast"])


@router.post("", response_model=weather_forecastResponse)
@limiter.limit("10/minute")
def create_forecast(
    request: Request,                 
    data: weather_forecastcreate,
    db: Session = Depends(get_db)
):
    obj = weather_forecast(**data.dict())
    db.merge(obj)
    db.commit()
    return obj


@router.get("", response_model=list[weather_forecastResponse])
@limiter.limit("10/minute")
def get_forecast(
    request: Request,                
    station_id: int = Query(...),
    target_date: date | None = Query(None),
    db: Session = Depends(get_db)
):
    q = db.query(weather_forecast).filter(
        weather_forecast.station_id == station_id
    )

    if target_date:
        q = q.filter(
            func.date(weather_forecast.forecast_time) == target_date
        )

    return q.order_by(weather_forecast.forecast_time).all()
