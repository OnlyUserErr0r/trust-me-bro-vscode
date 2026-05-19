from app.models.product import Product
from app.models.order import Order
from app.models.cart import Cart

products: dict[int, Product] = {
    1: Product(id=1, name="Wireless Headphones", description="Over-ear noise cancelling", price=79.99, stock=42, category="Electronics"),
    2: Product(id=2, name="Mechanical Keyboard", description="TKL, Brown switches", price=119.95, stock=15, category="Electronics"),
    3: Product(id=3, name="Desk Lamp", description="LED, adjustable brightness", price=34.50, stock=60, category="Home Office"),
    4: Product(id=4, name="USB-C Hub", description="7-in-1 multiport adapter", price=29.99, stock=80, category="Electronics"),
    5: Product(id=5, name="Notebook", description="Hardcover, 200 pages", price=12.00, stock=200, category="Stationery"),
}

orders: dict[int, Order] = {}

carts: dict[str, Cart] = {}

_next_product_id = 6
_next_order_id = 1


def next_product_id() -> int:
    global _next_product_id
    pid = _next_product_id
    _next_product_id += 1
    return pid


def next_order_id() -> int:
    global _next_order_id
    oid = _next_order_id
    _next_order_id += 1
    return oid
