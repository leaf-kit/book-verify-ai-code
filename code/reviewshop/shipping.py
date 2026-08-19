"""배송비. 무료 기준은 이상이다."""

FREE_FROM = 30_000
FEE = 3_000


def shipping_fee(order_total: int) -> int:
    """무료 기준 이상이면 0원. 기준값 자신도 무료다."""
    return 0 if order_total >= FREE_FROM else FEE
