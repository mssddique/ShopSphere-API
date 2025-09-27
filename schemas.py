# schemas.py
from pydantic import BaseModel
from typing import Optional

# --- User schemas ---
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

# --- Product schemas ---
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int

class ProductOut(ProductBase):
    id: int

    class Config:
        orm_mode = True

# --- Cart schemas ---
class CartItem(BaseModel):
    product_id: int
    quantity: int

# --- Order schemas ---
class OrderOut(BaseModel):
    id: int
    total_price: float
    status: str

    class Config:
        orm_mode = True
