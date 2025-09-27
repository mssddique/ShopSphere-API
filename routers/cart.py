# routers/cart.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import schemas, crud
from database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/add/{user_id}")
def add_to_cart(user_id: int, item: schemas.CartItem, db: Session = Depends(get_db)):
    return crud.add_to_cart(db, user_id, item)

@router.get("/{user_id}")
def view_cart(user_id: int, db: Session = Depends(get_db)):
    return crud.get_cart_items(db, user_id)
