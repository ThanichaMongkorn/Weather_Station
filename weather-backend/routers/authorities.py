from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from model import authorities
from schema import authoritiescreate
from security import hash_password, verify_password

router = APIRouter(
    prefix="/authorities",
    tags=["Authorities"]
)

@router.post("", response_model=authoritiescreate)
def create_authority(
    body: authoritiescreate,
    db: Session = Depends(get_db)
):
    existing = (
        db.query(authorities)
        .filter(authorities.employee_id == body.employee_id)
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="Employee already exists")

    user = authorities(
        employee_id=body.employee_id,
        employee_name=body.employee_name,
        password=hash_password(body.password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user

@router.post("/login")
def login(
    body: dict,
    db: Session = Depends(get_db)
):
    user = (
        db.query(authorities)
        .filter(authorities.employee_name == body["username"])
        .first()
    )

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(body["password"], user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "message": "Login successful",
        "employee_id": user.employee_id,
        "username": user.employee_name
    }