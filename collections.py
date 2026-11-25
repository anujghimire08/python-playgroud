products = ["Bat", "Ball", "Net"]
products.append("Shoes")
print("List:", products)

coordinates = (10, 20)
print("Tuple:", coordinates)

categories = {"Bats", "Balls", "Bats"}
print("Set:", categories)

product = {
    "name": "Rozena 2.1 Red",
    "price": 4500,
    "available": True
}

product["price"] = 4700

print("Dictionary:", product)
print("Product name:", product.get("name"))