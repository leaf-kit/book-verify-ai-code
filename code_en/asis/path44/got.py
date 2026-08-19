"""Coupon redemption."""

import time


def redeem(coupons, used_log, notifications, code, user):
    """Redeem a coupon for a user."""
    coupon = coupons.get(code)
    if coupon is None:
        return False
    if coupon["used"]:
        return False

    time.sleep(0.01)          # a delay standing in for a round trip to the store
    coupon["used"] = True
    used_log.append({"code": code, "user": user})
    notifications.append(f"{user}, coupon {code} redeemed")
    return True
