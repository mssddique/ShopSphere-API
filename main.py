# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# import DB/session/base and models (these files must be created by your teammates)
from database import engine, SessionLocal, Base
import models

# import routers (teammates should expose `router` objects in these files)
from routers import users, products, cart, orders

app = FastAPI(
    title="ShopSphere API",
    version="1.0",
    description="Simple E-Commerce backend (10 preloaded products)."
)

# --- CORS (so you can test from any client/browser) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],            # for development use "*"; in production set specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Startup: create tables and pre-populate 10 products if table empty ---
@app.on_event("startup")
def startup():
    # Ensure all tables defined in models are created
    Base.metadata.create_all(bind=engine)

    # Pre-populate 10 products only if none exist yet
    db = SessionLocal()
    try:
        existing_count = db.query(models.Product).count()
        if existing_count == 0:
            product_list = [
                {"name": "Classic T-Shirt", "description": "Comfortable cotton t-shirt", "price": 699.0, "stock": 50},
                {"name": "Denim Jeans", "description": "Slim-fit blue jeans", "price": 2599.0, "stock": 30},
                {"name": "Sneaker Shoes", "description": "Lightweight running shoes", "price": 3499.0, "stock": 20},
                {"name": "Leather Wallet", "description": "Genuine leather wallet", "price": 999.0, "stock": 40},
                {"name": "Sports Cap", "description": "Breathable sports cap", "price": 399.0, "stock": 80},
                {"name": "Formal Shirt", "description": "Cotton formal shirt", "price": 1299.0, "stock": 25},
                {"name": "Backpack", "description": "Durable travel backpack", "price": 1999.0, "stock": 15},
                {"name": "Wrist Watch", "description": "Analog wrist watch", "price": 2999.0, "stock": 10},
                {"name": "Sunglasses", "description": "UV-protection sunglasses", "price": 749.0, "stock": 35},
                {"name": "Phone Case", "description": "Shockproof phone case", "price": 499.0, "stock": 60},
            ]
            for p in product_list:
                prod = models.Product(
                    name=p["name"],
                    description=p["description"],
                    price=p["price"],
                    stock=p["stock"],
                )
                db.add(prod)
            db.commit()
    finally:
        db.close()

# --- Include routers (teammates must create these router files and name the router variable `router`) ---
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(products.router, prefix="/products", tags=["Products"])
app.include_router(cart.router, prefix="/cart", tags=["Cart"])
app.include_router(orders.router, prefix="/orders", tags=["Orders"])

# --- Simple root ---
@app.get("/")
def read_root():
    return {"message": "Welcome to ShopSphere API. Open /docs to test endpoints."}

# --- Run with: uvicorn main:app --reload ---
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
