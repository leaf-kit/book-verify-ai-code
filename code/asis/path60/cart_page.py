"""장바구니 화면에서 쓰는 배송비 안내."""

FREE_SHIPPING_MIN = 50_000
FEE = 3_000


def shipping_message(subtotal: int) -> str:
    """무료배송까지 얼마 남았는지 알려준다."""
    if subtotal >= FREE_SHIPPING_MIN:
        return "무료배송"
    left = FREE_SHIPPING_MIN - subtotal
    return f"{left:,}원 더 담으면 무료배송"


def display_fee(subtotal: int) -> int:
    """화면에 보여줄 배송비."""
    return 0 if subtotal >= FREE_SHIPPING_MIN else FEE
