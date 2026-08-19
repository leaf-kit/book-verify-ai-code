"""Shipping fee used by the order API."""

FREE_SHIPPING_THRESHOLD = 30_000
SHIPPING_FEE = 3_000


def shipping_fee(subtotal: int) -> int:
    """Free once the subtotal reaches the threshold."""
    return 0 if subtotal >= FREE_SHIPPING_THRESHOLD else SHIPPING_FEE
