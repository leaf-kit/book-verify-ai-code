"""Shipping fee calculation."""

FREE_SHIPPING_THRESHOLD = 30000
SHIPPING_FEE = 3000


def get_shipping_fee(order_total: float) -> int:
    """Return the shipping fee for an order."""
    if order_total > FREE_SHIPPING_THRESHOLD:  # <-- a cart of exactly 30,000 pays 3,000
        return 0
    return SHIPPING_FEE
