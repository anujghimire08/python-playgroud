from fastapi import FastAPI

app = FastAPI()

@app.get("/api/v1/products")
def get_products_v1():
    return [
        {
            "id": 101,
            "name": "Butterfly Bat",
            "price": 5000
        }
    ]


@app.get("/api/v2/products")
def get_products_v2():
    return [
        {
            "id": 101,
            "name": "Butterfly Bat",
            "pricing": {
                "amount": 5000,
                "currency": "NPR"
            }
        }
    ]