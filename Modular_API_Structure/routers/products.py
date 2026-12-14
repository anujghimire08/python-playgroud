from fastapi import APIRouter, HTTPException, Request
from schemas.products import ProductCreate, ProductResponse
from services.products import get_all_products, get_products_by_id, create_product

router = APIRouter(prefix="/products",tags=["products"])

@router.get("", response_model=list[ProductResponse])
def get_products():
  return get_all_products()

@router.post("", response_model=ProductResponse, status_code=201)
def create_products(product: ProductCreate):
 return create_product(product.model_dump())

@router.get("/{product_id}")
def get_product_by_id(product_id: int):

  product = get_products_by_id(product_id)
  if product is None:
    raise HTTPException(status_code=404,  detail="Product not found")
  return product


@router.get("/resource-check")
async def resource_check(request: Request):
    client = request.app.state.http_client

    return {
        "resource": "HTTPX AsyncClient",
        "available": not client.is_closed
    }