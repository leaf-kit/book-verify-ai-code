"""환불 정책. 좁힌 스펙 그대로 옮겼다."""

from datetime import date

FULL_DAYS = 7
HALF_DAYS = 30


def refund_amount(amount: int, ordered_on: date, today: date) -> int:
    """주문 하나를 환불액으로 바꾼다. 등급과 배송 상태는 여기서 모른다."""
    if amount < 0:
        raise ValueError("금액은 음수가 될 수 없다")
    if today < ordered_on:
        raise ValueError("주문일이 오늘보다 뒤일 수 없다")

    days = (today - ordered_on).days
    if days <= FULL_DAYS:
        return amount
    if days <= HALF_DAYS:
        return amount // 2
    return 0
