from fastapi import FastAPI
from app.routers import products, orders, cart

app = FastAPI(
    title="ShopCore API",
    description="E-commerce backend service",
    version="1.0.0",
)

app.include_router(products.router)
app.include_router(orders.router)
app.include_router(cart.router)


@app.get("/health")
def health():
    return {"status": "ok"}
