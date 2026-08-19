"""쿠폰 검사. 거절과 오류를 다른 것으로 다룬다."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Coupon:
    expires_on: date
    min_order: int
    used: bool = False


def rejection_reason(coupon: Coupon, order_total: int,
                     today: date) -> str | None:
    """쓸 수 없으면 그 이유를, 쓸 수 있으면 None 을 돌려준다.

    쿠폰 자료가 망가진 경우는 여기서 잡지 않는다. 위로 올려보낸다.
    """
    if coupon.used:
        return "이미 쓴 쿠폰"
    if today > coupon.expires_on:
        return "만료된 쿠폰"
    if order_total < coupon.min_order:
        return "최소 주문 금액 미달"
    return None
