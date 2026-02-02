from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from core.deps import get_db
from model import station
from schema import stationcreate
from core.rate_limit import limiter

router = APIRouter()

@router.get("")
@limiter.limit("30/minute")
def get_stations(request: Request,db: Session = Depends(get_db)):
    return db.query(station).all()

@router.post("")
@limiter.limit("10/minute")
def create_station(request: Request,payload: stationcreate, db: Session = Depends(get_db)):
    row = station(**payload.dict())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
