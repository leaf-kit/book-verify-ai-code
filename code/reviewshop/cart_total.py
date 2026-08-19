"""장바구니 합계. 도구가 못 잡은 경계까지 넣었다."""

from decimal import Decimal

MEMBER_DISCOUNT = 1_000
MEMBER_DISCOUNT_FROM = 30_000


def cart_total(items: list[dict], coupon_rate: Decimal = Decimal(0),
               member: bool = False) -> int:
    """항목 합계에 쿠폰과 회원 할인을 적용한다."""
    if not Decimal(0) <= coupon_rate <= Decimal(1):
        raise ValueError(f"쿠폰율은 0과 1 사이여야 한다: {coupon_rate}")

    total = sum(item["price"] * item["qty"] for item in items)
    total = int(Decimal(total) * (Decimal(1) - coupon_rate))

    if member and total >= MEMBER_DISCOUNT_FROM:
        total -= MEMBER_DISCOUNT
    return total
