from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field



app = FastAPI()

class ProductUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=20)
    price: float = Field(gt=0)
    stock: int = Field(ge=0) 

class ProductPatch(BaseModel):
    name: str | None = None
    price: float | None = None
    stock: int | None = None




products = {
    101: {
        "id": 101,
        "name": "Butterfly Bat",
        "price": 5000,
        "stock": 20
    }
}


@app.get("/products/{product_id}")
def get_product(product_id: int):
    return products[product_id]



@app.put("/products/{product_id}")
def put_product(product_id : int , product: ProductUpdate):
    if(product_id not in products):
        raise HTTPException(status_code=404, detail="Product not found")
    products[product_id] = {
        "id": product_id,
        **product.model_dump()
    }
    return products[product_id]
    
    

@app.patch("/products/{product_id}")
def patch_product(product_id: int , product: ProductPatch):
   if(product_id not in products): 
        raise HTTPException(status_code=404, detail="Product not found")
   
   updates = product.model_dump(exclude_unset=True)

   if not updates:
        raise HTTPException(status_code=400, detail="No fields provided")
   
   products[product_id].update(updates)

   return products


   
   