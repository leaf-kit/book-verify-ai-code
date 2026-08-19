"""Shipping notice used on the cart page."""

FREE_SHIPPING_MIN = 50_000
FEE = 3_000


def shipping_message(subtotal: int) -> str:
    """Says how much is left until free shipping."""
    if subtotal >= FREE_SHIPPING_MIN:
        return "free shipping"
    left = FREE_SHIPPING_MIN - subtotal
    return f"add {left:,} won more for free shipping"


def display_fee(subtotal: int) -> int:
    """The shipping fee to show on screen."""
    return 0 if subtotal >= FREE_SHIPPING_MIN else FEE
