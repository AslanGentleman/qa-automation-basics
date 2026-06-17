from dataclasses import dataclass


@dataclass
class CartItem:
    name: str
    unit_price: float
    quantity: int


def calculate_item_total(item: CartItem) -> float:
    """Calculate total price for one cart item."""
    if item.unit_price < 0:
        raise ValueError("Unit price cannot be negative")

    if item.quantity < 0:
        raise ValueError("Quantity cannot be negative")

    return round(item.unit_price * item.quantity, 2)


def calculate_cart_total(items: list[CartItem], discount_percent: float = 0) -> float:
    """Calculate cart total with optional discount.

    Discount must be between 0 and 100.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount percent must be between 0 and 100")

    subtotal = sum(calculate_item_total(item) for item in items)
    discount = subtotal * (discount_percent / 100)
    return round(subtotal - discount, 2)
