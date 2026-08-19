"""Shipping fee. Shaped to match the other files in this repository."""

BASE_FEE = 3_000
FREE_FROM = 50_000
REMOTE_SURCHARGE = 3_000
REMOTE_AREAS = ("Jeju", "Ulleung")


def shipping_fee(amount: int, region: str) -> int:
    """Turns an order amount and a region into a fee. Whole won."""
    if amount < 0:
        raise ValueError(f"the amount cannot be negative: {amount}")
    if amount >= FREE_FROM:
        return 0
    if any(area in region for area in REMOTE_AREAS):
        return BASE_FEE + REMOTE_SURCHARGE
    return BASE_FEE
