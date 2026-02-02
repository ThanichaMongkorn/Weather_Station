from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import date

from core.deps import get_db
from service import graph_service

router = APIRouter(
    prefix="/graph",
    tags=["Graph"]
)


@router.get("/electric-current")
def get_electric_current_graph(
    station_id: int = Query(...),
    target_date: date = Query(...),
    db: Session = Depends(get_db)
):
    return graph_service.get_electric_current(
        db=db,
        station_id=station_id,
        target_date=target_date
    )
