"""가격 계산. 없음과 0을 다른 것으로 다룬다."""

from decimal import ROUND_HALF_UP, Decimal

DEFAULT_DISCOUNT = Decimal("0.10")


def final_price(price: int, rate: Decimal | None) -> int:
    """할인율이 None 이면 기본값을 쓰고, 0이면 할인을 안 한다."""
    if rate is None:
        rate = DEFAULT_DISCOUNT
    if not Decimal(0) <= rate <= Decimal(1):
        raise ValueError(f"할인율은 0과 1 사이여야 한다: {rate}")
    won = Decimal(price) * (Decimal(1) - rate)
    return int(won.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def order_label(count: int | None) -> str:
    """세어 본 적이 없으면 모른다고 말한다."""
    if count is None:
        return "아직 세지 않음"
    if count < 0:
        raise ValueError("주문 수는 음수가 될 수 없다")
    if count == 0:
        return "주문 없음"
    return f"{count}건"
