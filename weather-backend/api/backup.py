# api/backup.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.deps import get_db
from service.backup_service import backup_station_table

router = APIRouter(prefix="/backup", tags=["Backup"])


@router.post("/station")
def backup_station(db: Session = Depends(get_db)):
    return backup_station_table(db)
