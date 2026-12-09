from fastapi import FastAPI, Request, HTTPException
import time
start = time.perf_counter()
app = FastAPI()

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