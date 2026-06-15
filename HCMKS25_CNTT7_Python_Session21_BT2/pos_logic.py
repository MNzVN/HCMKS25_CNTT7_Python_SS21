import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

class ItemNotFoundError(Exception):
    """Item not found."""
    pass

class InvalidQuantityError(Exception):
    """Invalid quantity."""
    pass

def add_to_order(order, drink_code, quantity):
    """Add item to order."""
    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError

    if quantity <= 0:
        raise InvalidQuantityError

    order.append({
        "code": drink_code,
        "quantity": quantity
    })

    logging.info(
        f"Added {quantity} of {drink_code} to order"
    )

def calculate_total(order):
    """Calculate total."""
    total = 0

    for item in order:
        price = DRINK_MENU[item["code"]]["price"]
        total += price * item["quantity"]

    return total