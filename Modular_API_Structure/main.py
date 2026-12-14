from fastapi import FastAPI, Request
from routers.products import router as products_router
from contextlib import asynccontextmanager
import httpx

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting SpinZone API...")

    async with httpx.AsyncClient(timeout=10) as client:
        app.state.http_client = client

        yield

    print("HTTPX client closed:", client.is_closed)
    print("Shutting down SpinZone API...")


app = FastAPI(
    title="SpinZone API",
    lifespan=lifespan
)

app.include_router(products_router,prefix="/api/v1")


@app.get("/")
def home():
    return {"message": "SpinZone API is running"}

@app.get("/resource-check")
async def resource_check(request: Request):
    client = request.app.state.http_client

    return {
        "resource": "HTTPX AsyncClient",
        "available": not client.is_closed,
        "timeout": 10
    }