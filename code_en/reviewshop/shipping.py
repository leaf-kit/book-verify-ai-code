"""Shipping fee. The free threshold is inclusive."""

FREE_FROM = 30_000
FEE = 3_000


def shipping_fee(order_total: int) -> int:
    """Zero at or above the threshold. The threshold itself ships free."""
    return 0 if order_total >= FREE_FROM else FEE
