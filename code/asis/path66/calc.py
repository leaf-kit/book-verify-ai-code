"""배송비 계산. 맞는 판과 틀린 판을 나란히 둔다."""

FREE_FROM = 30_000
FEE = 3_000


def shipping_fee(subtotal):
    """기준 이상이면 무료. 이게 맞는 판이다."""
    return 0 if subtotal >= FREE_FROM else FEE


def shipping_fee_buggy(subtotal):
    """경계가 하나 어긋난 판. 기준값 자신이 무료가 아니다."""
    return 0 if subtotal > FREE_FROM else FEE
