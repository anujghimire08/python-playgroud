# normal way :
prices = [10,20,30,40,50]
price_above_20 = []
for price in prices: 
  if price >20:
    price_above_20.append(price)
print(price_above_20)

# comprehesion way :
price_below_40 = [price for price in prices if price < 40 ]
print(price_below_40)


products = [
    {"name": "Bat", "price": 4700},
    {"name": "Ball", "price": 150},
    {"name": "Net", "price": 1200},
    {"name": "Shoes", "price": 5500}
]

products_price_above_1k = [product for product in products if product["price"] > 1000]
print(products_price_above_1k)

