from pydantic import BaseModel, Field
from typing import List


class CartItem(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)


class Cart(BaseModel):
    user_id: str
    items: List[CartItem] = []

    @property
    def total_items(self) -> int:
        return sum(i.quantity for i in self.items)
