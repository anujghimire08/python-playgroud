from fastapi import FastAPI
from routers.products import router as products_router

app = FastAPI(title="SpinZone API")

app.include_router(products_router,prefix="/api/v1")