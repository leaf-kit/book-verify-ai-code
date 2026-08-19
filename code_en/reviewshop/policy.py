"""The one place a value is decided. Cart page and checkout both read here."""

FREE_SHIPPING_FROM = 30_000
SHIPPING_FEE = 3_000


def shipping_fee(subtotal: int) -> int:
    """Zero once the subtotal reaches the threshold."""
    if subtotal < 0:
        raise ValueError("the subtotal cannot be negative")
    return 0 if subtotal >= FREE_SHIPPING_FROM else SHIPPING_FEE


def shipping_message(subtotal: int) -> str:
    """How much is left until free shipping. Same threshold as above."""
    if shipping_fee(subtotal) == 0:
        return "free shipping"
    return f"add {FREE_SHIPPING_FROM - subtotal:,} won more for free shipping"
