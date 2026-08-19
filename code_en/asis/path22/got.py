"""Final checkout amount. The tests came first, this came after."""

FREE_FROM = 30_000
FEE = 3_000


def final_amount(subtotal: int, coupon: int = 0) -> int:
    """Subtotal minus coupon, plus shipping, as the final amount."""
    if subtotal < 0 or coupon < 0:
        raise ValueError("amounts cannot be negative")
    discounted = max(subtotal - coupon, 0)
    fee = 0 if discounted >= FREE_FROM else FEE
    return discounted + fee
