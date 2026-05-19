from fastapi import APIRouter, HTTPException
from app.models.cart import Cart, CartItem
from app.data import store

router = APIRouter(prefix="/cart", tags=["cart"])


def _get_or_create_cart(user_id: str) -> Cart:
    if user_id not in store.carts:
        store.carts[user_id] = Cart(user_id=user_id)
    return store.carts[user_id]


@router.get("/{user_id}", response_model=Cart)
def get_cart(user_id: str):
    return _get_or_create_cart(user_id)


@router.post("/{user_id}/items", response_model=Cart, status_code=201)
def add_item(user_id: str, item: CartItem):
    if item.product_id not in store.products:
        raise HTTPException(status_code=404, detail="Product not found")

    cart = _get_or_create_cart(user_id)
    for existing in cart.items:
        if existing.product_id == item.product_id:
            existing.quantity += item.quantity
            return cart

    cart.items.append(item)
    return cart


@router.delete("/{user_id}/items/{product_id}", response_model=Cart)
def remove_item(user_id: str, product_id: int):
    cart = _get_or_create_cart(user_id)
    cart.items = [i for i in cart.items if i.product_id != product_id]
    return cart


@router.delete("/{user_id}", status_code=204)
def clear_cart(user_id: str):
    store.carts.pop(user_id, None)
