import pytest

from qa_basics.cart import CartItem, calculate_item_total, calculate_cart_total


def test_calculate_item_total():
    item = CartItem(name="Health Potion", unit_price=10.0, quantity=3)

    assert calculate_item_total(item) == 30.0


def test_calculate_cart_total_without_discount():
    items = [
        CartItem(name="Health Potion", unit_price=10.0, quantity=2),
        CartItem(name="Mana Potion", unit_price=15.0, quantity=1),
    ]

    assert calculate_cart_total(items) == 35.0


def test_calculate_cart_total_with_discount():
    items = [CartItem(name="Game DLC", unit_price=100.0, quantity=1)]

    assert calculate_cart_total(items, discount_percent=20) == 80.0


@pytest.mark.parametrize("discount", [-1, 101])
def test_discount_must_be_between_zero_and_one_hundred(discount):
    items = [CartItem(name="Game DLC", unit_price=100.0, quantity=1)]

    with pytest.raises(ValueError, match="Discount percent must be between 0 and 100"):
        calculate_cart_total(items, discount_percent=discount)


def test_unit_price_cannot_be_negative():
    item = CartItem(name="Invalid Item", unit_price=-10.0, quantity=1)

    with pytest.raises(ValueError, match="Unit price cannot be negative"):
        calculate_item_total(item)


def test_quantity_cannot_be_negative():
    item = CartItem(name="Invalid Item", unit_price=10.0, quantity=-1)

    with pytest.raises(ValueError, match="Quantity cannot be negative"):
        calculate_item_total(item)
