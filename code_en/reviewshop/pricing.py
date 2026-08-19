"""Pricing. Missing and zero are treated as different things."""

from decimal import ROUND_HALF_UP, Decimal

DEFAULT_DISCOUNT = Decimal("0.10")


def final_price(price: int, rate: Decimal | None) -> int:
    """None means use the default. Zero means no discount at all."""
    if rate is None:
        rate = DEFAULT_DISCOUNT
    if not Decimal(0) <= rate <= Decimal(1):
        raise ValueError(f"the discount rate must be between 0 and 1: {rate}")
    won = Decimal(price) * (Decimal(1) - rate)
    return int(won.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def order_label(count: int | None) -> str:
    """If nobody has counted yet, say so instead of guessing."""
    if count is None:
        return "not counted yet"
    if count < 0:
        raise ValueError("the order count cannot be negative")
    if count == 0:
        return "no orders"
    return f"{count} orders"
