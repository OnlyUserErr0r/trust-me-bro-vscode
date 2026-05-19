from fastapi import APIRouter, HTTPException
from app.models.order import Order, OrderCreate, OrderStatus, OrderStatusUpdate
from app.data import store

router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("/", response_model=list[Order])
def list_orders():
    return list(store.orders.values())


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: int):
    order = store.orders.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.post("/", response_model=Order, status_code=201)
def create_order(body: OrderCreate):
    for item in body.items:
        product = store.products.get(item.product_id)
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for product {item.product_id}")

    total = sum(item.unit_price * item.quantity for item in body.items)
    oid = store.next_order_id()
    order = Order(id=oid, total=total, **body.model_dump())
    store.orders[oid] = order

    for item in body.items:
        p = store.products[item.product_id]
        store.products[item.product_id] = p.model_copy(update={"stock": p.stock - item.quantity})

    return order


@router.patch("/{order_id}/status", response_model=Order)
def update_order_status(order_id: int, body: OrderStatusUpdate):
    order = store.orders.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    store.orders[order_id] = order.model_copy(update={"status": body.status})
    return store.orders[order_id]
