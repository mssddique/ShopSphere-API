# routers/orders.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import crud
from database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/place/{user_id}")
def place_order(user_id: int, db: Session = Depends(get_db)):
    return crud.create_order(db, user_id)

@router.get("/{user_id}")
def list_orders(user_id: int, db: Session = Depends(get_db)):
    return crud.get_orders(db, user_id)
