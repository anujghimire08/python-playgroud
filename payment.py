import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def process_payment(amount):
    if amount <= 0:
        logging.error("Invalid payment amount")
        raise ValueError("Amount must be positive")

    logging.info("Payment processed successfully")
    return True

process_payment(-500)