"""주문 API 에서 쓰는 배송비 계산."""

FREE_SHIPPING_THRESHOLD = 30_000
SHIPPING_FEE = 3_000


def shipping_fee(subtotal: int) -> int:
    """소계가 기준 이상이면 무료."""
    return 0 if subtotal >= FREE_SHIPPING_THRESHOLD else SHIPPING_FEE
