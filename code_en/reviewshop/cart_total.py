"""Cart total. It carries the edge the tool did not catch."""

from decimal import Decimal

MEMBER_DISCOUNT = 1_000
MEMBER_DISCOUNT_FROM = 30_000


def cart_total(items: list[dict], coupon_rate: Decimal = Decimal(0),
               member: bool = False) -> int:
    """Sums the items, then applies the coupon and the member discount."""
    if not Decimal(0) <= coupon_rate <= Decimal(1):
        raise ValueError(f"the coupon rate must be between 0 and 1: {coupon_rate}")

    total = sum(item["price"] * item["qty"] for item in items)
    total = int(Decimal(total) * (Decimal(1) - coupon_rate))

    if member and total >= MEMBER_DISCOUNT_FROM:
        total -= MEMBER_DISCOUNT
    return total
