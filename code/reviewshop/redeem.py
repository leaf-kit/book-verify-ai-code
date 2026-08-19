"""쿠폰 사용 처리. 상태를 바꾸는 일만 하고, 알림은 부르는 쪽이 한다."""

import threading


class AlreadyUsed(Exception):
    """이미 쓴 쿠폰이다. 거절이지 오류가 아니다."""


_LOCK = threading.Lock()


def redeem(coupons: dict, code: str, user: str) -> dict:
    """쿠폰을 사용 처리하고 무슨 일이 있었는지 돌려준다."""
    with _LOCK:
        coupon = coupons.get(code)
        if coupon is None:
            raise KeyError(f"없는 쿠폰이다: {code}")
        if coupon["used"]:
            raise AlreadyUsed(f"이미 쓴 쿠폰이다: {code}")
        coupon["used"] = True
    return {"code": code, "user": user}
