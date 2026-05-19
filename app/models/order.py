from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class OrderStatus(str, Enum):
    pending = "pending"
    confirmed = "confirmed"
    shipped = "shipped"
    delivered = "delivered"
    cancelled = "cancelled"


class OrderItem(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    unit_price: float


class OrderCreate(BaseModel):
    customer_email: str
    items: List[OrderItem]
    shipping_address: str


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class Order(OrderCreate):
    id: int
    status: OrderStatus = OrderStatus.pending
    total: float
