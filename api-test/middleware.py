from fastapi import FastAPI, Request

app = FastAPI( telemetry={
        "tracing": False,
        "metrics": False,
        "logs": False
    })

@app.middleware("http")
async def my_middleware(request: Request, call_next):

    print("A")

    response = await call_next(request)

    print("B")

    return response


@app.get("/")
def home():
    print("C")
    return {"message": "Hello"}