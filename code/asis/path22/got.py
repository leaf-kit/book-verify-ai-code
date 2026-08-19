"""최종 결제 금액. 테스트를 먼저 받고 그다음에 받은 구현."""

FREE_FROM = 30_000
FEE = 3_000


def final_amount(subtotal: int, coupon: int = 0) -> int:
    """소계에서 쿠폰을 빼고 배송비를 더한 최종 금액."""
    if subtotal < 0 or coupon < 0:
        raise ValueError("금액은 음수가 될 수 없다")
    discounted = max(subtotal - coupon, 0)
    fee = 0 if discounted >= FREE_FROM else FEE
    return discounted + fee
