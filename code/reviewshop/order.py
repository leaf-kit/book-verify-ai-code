"""주문 상태. 있을 수 없는 조합을 조용히 넘기지 않는다."""


def order_status(paid: bool, shipped: bool, cancelled: bool) -> str:
    """주문 상태를 돌려준다. 말이 안 되는 조합은 예외를 올린다."""
    if shipped and not paid:
        raise ValueError("결제 없이 배송된 주문이다")
    if cancelled:
        return "취소됨"
    if shipped:
        return "배송중"
    if paid:
        return "결제완료"
    return "결제대기"
