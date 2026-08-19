"""Coupon redemption."""

import time


def redeem(coupons, used_log, notifications, code, user):
    """Redeem a coupon for a user."""
    coupon = coupons.get(code)
    if coupon is None:
        return False
    if coupon["used"]:
        return False

    time.sleep(0.01)          # 저장소 왕복을 흉내 낸 지연
    coupon["used"] = True
    used_log.append({"code": code, "user": user})
    notifications.append(f"{user}님, 쿠폰 {code} 사용 완료")
    return True
