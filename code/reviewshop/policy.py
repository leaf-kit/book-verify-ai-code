"""값이 정해지는 한 곳. 화면도 결제도 여기를 본다."""

FREE_SHIPPING_FROM = 30_000
SHIPPING_FEE = 3_000


def shipping_fee(subtotal: int) -> int:
    """소계가 기준 이상이면 0원."""
    if subtotal < 0:
        raise ValueError("소계는 음수가 될 수 없다")
    return 0 if subtotal >= FREE_SHIPPING_FROM else SHIPPING_FEE


def shipping_message(subtotal: int) -> str:
    """무료배송까지 얼마 남았는지. 기준은 위와 같은 값을 쓴다."""
    if shipping_fee(subtotal) == 0:
        return "무료배송"
    return f"{FREE_SHIPPING_FROM - subtotal:,}원 더 담으면 무료배송"
