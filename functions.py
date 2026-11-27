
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



def calculate_total(*rest):
    print(sum(rest))

calculate_total(1,2,3)  