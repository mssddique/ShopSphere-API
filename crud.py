# crud.py
from sqlalchemy.orm import Session
import models, schemas

# --- Users ---
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(username=user.username, email=user.email, password=user.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

# --- Products ---
def get_products(db: Session):
    return db.query(models.Product).all()

def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def create_product(db: Session, product: schemas.ProductBase):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# --- Cart ---
def add_to_cart(db: Session, user_id: int, item: schemas.CartItem):
    db_cart = models.Cart(user_id=user_id, product_id=item.product_id, quantity=item.quantity)
    db.add(db_cart)
    db.commit()
    db.refresh(db_cart)
    return db_cart

def get_cart_items(db: Session, user_id: int):
    return db.query(models.Cart).filter(models.Cart.user_id == user_id).all()

# --- Orders ---
def create_order(db: Session, user_id: int):
    cart_items = db.query(models.Cart).filter(models.Cart.user_id == user_id).all()
    if not cart_items:
        return None
    total = 0
    for item in cart_items:
        product = db.query(models.Product).filter(models.Product.id == item.product_id).first()
        if product:
            total += product.price * item.quantity
            product.stock -= item.quantity
    order = models.Order(user_id=user_id, total_price=total, status="confirmed")
    db.add(order)
    db.query(models.Cart).filter(models.Cart.user_id == user_id).delete()
    db.commit()
    db.refresh(order)
    return order

def get_orders(db: Session, user_id: int):
    return db.query(models.Order).filter(models.Order.user_id == user_id).all()
