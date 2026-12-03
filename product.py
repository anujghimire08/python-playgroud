import logging
def calculate_total(price: float, quantity: int) -> float:
    discount = 100
    if price < 0:
        raise ValueError("Price cannot be negative")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    breakpoint()
    total = price * quantity - discount
    return total

print(calculate_total(4700,2))

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
 )

logging.info("SpinZone application started")
logging.warning("Low product inventory")
logging.error("Payment failed")
