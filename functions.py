
# def calculate_subtotal(price, quantity):
#     return price * quantity


# def calculate_delivery(subtotal, delivery_charge=150):
#     if subtotal >= 5000:
#         return 0

#     return delivery_charge


# def calculate_final_total(price, quantity, delivery_charge=150):
#     subtotal = calculate_subtotal(price, quantity)

#     delivery = calculate_delivery(
#         subtotal,
#         delivery_charge
#     )

#     final_total = subtotal + delivery

#     return final_total


# # Order 1
# order_total = calculate_final_total(4700, 2)

# print("Order total:", order_total)


# # Order 2
# order_total = calculate_final_total(
#     price=2500,
#     quantity=1,
#     delivery_charge=150
# )

# print("Order total:", order_total)


# gives data in tuples - args[0] to access
def calculate_total(*args):
    print(sum(args))

calculate_total(1,2,3)  

# gives data in dict - args["key"] to access
def product_info (**kwargs) : 
    print("Name:", kwargs["name"])
    print("Price:", kwargs["price"])
    print("Stock:", kwargs["stock"])



product_info(name="Rozena 2.1 Red",
    price=4700,
    stock=10,
    color="Red")

# lambda

products = [
    {"name": "Bat", "price": 4700},
    {"name": "Ball", "price": 150},
    {"name": "Net", "price": 1200}
]

lowest_highest_price_list = sorted( products,  key=lambda product: product["price"])
print(lowest_highest_price_list)

highest_lowest_price_list = sorted(products,key=lambda product: product["price"], reverse=True)
print(highest_lowest_price_list)

price_greaterthan_1k = filter(lambda product: product["price"] > 1000 ,products)
print(list(price_greaterthan_1k))
