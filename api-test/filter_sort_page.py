from fastapi import FastAPI, HTTPException, Query
import math

app = FastAPI()

products = [
    {"id": 101, "name": "Butterfly Bat", "category": "bat", "price": 5000},
    {"id": 102, "name": "Stiga Bat", "category": "bat", "price": 6500},
    {"id": 103, "name": "Table Tennis Ball", "category": "ball", "price": 500},
    {"id": 104, "name": "Training Bat", "category": "bat", "price": 3000},
    {"id": 105, "name": "Table Tennis Net", "category": "accessories", "price": 1200},
    {"id": 106, "name": "Premium Bat", "category": "bat", "price": 7000},
    {"id": 107, "name": "Practice Ball", "category": "ball", "price": 300},
]



filter_list = ["bat", "ball", "accessories"]
allowed_sort_fields = ["name", "price"]

@app.get("/products")
def get_products(
    category: str | None = Query(default=None),
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    sort_by : str = "price",
    order: str ="asc",
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1,le=100)
):
    filtered_products = products

    if (min_price is not None and
      max_price is not None and min_price > max_price ):
      raise HTTPException(
        status_code=400, detail="min_price cannot exceed max_price"
      )

    # Category filtering
    if category is not None and category not in filter_list:
      raise HTTPException(
            status_code=400,
            detail="Invalid category"
      )

    if category is not None:
        filtered_products = [
            product for product in filtered_products
            if product["category"] == category
        ]


    # Min price filtering
    if min_price is not None:
        filtered_products = [
            product for product in filtered_products
            if product["price"] >= min_price
        ]

    # Max price filtering
    if max_price is not None:
        filtered_products = [
            product for product in filtered_products
            if product["price"] <= max_price
        ]

  # sorting

    if sort_by not in allowed_sort_fields: 
      raise HTTPException(status_code=400, detail="Invalid sorting field")
    
    if order not in ["asc", "desc"]:
      raise HTTPException( status_code=400, detail="Invalid sorting order")

    filtered_products = sorted(filtered_products, key= lambda product: product[sort_by], reverse= order == "desc")

    total = len(filtered_products)

    # pagination
    offsset = (page - 1) * limit
    paginated_products = filtered_products[offsset:offsset + limit]
    total_pages = math.ceil(total  / limit)
    has_nxt = page < total_pages
    has_prev = page > 1


    return {
       "data": paginated_products,
       "pagination": {
        "page": page,
        "limit": limit,
        "total": total,
        "total_pages": total_pages,
        "has_next": has_nxt,
        "has_previous": has_prev
      }
    }


  
  

