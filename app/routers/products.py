from fastapi import APIRouter, HTTPException
from app.models.product import Product, ProductCreate, ProductUpdate
from app.data import store

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=list[Product])
def list_products():
    return list(store.products.values())


@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int):
    product = store.products.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/", response_model=Product, status_code=201)
def create_product(body: ProductCreate):
    pid = store.next_product_id()
    product = Product(id=pid, **body.model_dump())
    store.products[pid] = product
    return product


@router.put("/{product_id}", response_model=Product)
def update_product(product_id: int, body: ProductUpdate):
    product = store.products.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    updated = product.model_dump()
    updated.update({k: v for k, v in body.model_dump().items() if v is not None})
    store.products[product_id] = Product(**updated)
    return store.products[product_id]


@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int):
    if product_id not in store.products:
        raise HTTPException(status_code=404, detail="Product not found")
    del store.products[product_id]
