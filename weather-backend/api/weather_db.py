from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from slowapi import Limiter
from slowapi.util import get_remote_address

from core.deps import get_db
from model import weather_db
from schema import weather_dbcreate, weatherResponse
from core.rate_limit import limiter

router = APIRouter()
limiter = limiter

@router.get("", response_model=list[weatherResponse])
@limiter.limit("30/minute")
def get_weather(request: Request,station_id: int, db: Session = Depends(get_db)):
    records = db.query(weather_db).filter_by(station_id=station_id).all()
    return records

@router.post("", response_model=weatherResponse)
@limiter.limit("10/minute")  # ตัวอย่าง rate limit
def create_weather(request: Request, payload: weather_dbcreate, db: Session = Depends(get_db)):
    # ตรวจสอบ duplicate primary key (station_id + recorded)
    existing = db.query(weather_db).filter_by(
        station_id=payload.station_id, recorded=payload.recorded
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Record already exists for this station and timestamp")
    
    row = weather_db(**payload.dict())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


