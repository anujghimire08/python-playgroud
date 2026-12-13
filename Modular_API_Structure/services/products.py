products = [
    {"id": 101, "name": "Butterfly Bat", "category": "bat", "price": 5000},
    {"id": 102, "name": "Stiga Bat", "category": "bat", "price": 6500},
    {"id": 103, "name": "Table Tennis Ball", "category": "ball", "price": 500},
    {"id": 104, "name": "Training Bat", "category": "bat", "price": 3000},
    {"id": 105, "name": "Table Tennis Net", "category": "accessories", "price": 1200},
    {"id": 106, "name": "Premium Bat", "category": "bat", "price": 7000},
    {"id": 107, "name": "Practice Ball", "category": "ball", "price": 300},
]



def get_all_products():
    return products


def create_product(product_data: dict):

    new_product = {
        "id": len(products) + 1,
        **product_data
    }

    products.append(new_product)

    return new_product

def get_products_by_id(product_id: int):
    for product in products:
        if product.get(id) == product_id:
            return product

    return None