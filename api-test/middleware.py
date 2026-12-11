from fastapi import requests, FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import time
start = time.perf_counter()
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type", "Authorization"],
)

@app.middleware("http")
async def my_middleware(request: Request, call_next):

    print("A")
    print(request.method)
    response = await call_next(request)

    print("B")
    end = time.perf_counter()

    duration = end - start
    response.headers["Process-Time"] = str(duration)
    

    return response


@app.get("/")
def home():
    print("C")
    return {"message": "Hello"}

@app.get("/products/{product_id}")
def get_product(product_id: int):

    if product_id <= 0:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {"product_id": product_id}