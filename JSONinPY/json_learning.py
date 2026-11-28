import json

product = {
    "name": "Rozena 2.1 Red",
    "price": 4700,
    "available": True
}

product_json = json.dumps(product)
print(product_json.price)
print(type(product_json))
print(type(product))

with open("product.json", "w",encoding="utf-8") as file:
  json.dump(product,file, indent=2)

print(json.loads(product_json))



# reading json file
with open("product.json", "r", encoding="utf-8") as file:
  product_from_json = json.load(file)

print(product_from_json)


# import json loads the Python JSON module.
# json.load(file) reads JSON data from a file and converts it into a Python object (often a dictionary).
# json.loads(string) converts a JSON-formatted string into a Python object.
# json.load(file) reads and parses a JSON file.
# json.loads(text) parses JSON text.