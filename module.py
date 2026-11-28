# import calculator - import all module 
# import calculator as calc -  import all as alias
from  calculator import add,subtract,multiply
from products.catalog import get_product
from products.pricing import calculate_discount

print(add(1,2,3))
print(subtract(2,1))
print(multiply(1,2))


product = get_product()

discounted_price = calculate_discount(
    product["price"],
    10
)

print(product)
print("Discounted price:", discounted_price)