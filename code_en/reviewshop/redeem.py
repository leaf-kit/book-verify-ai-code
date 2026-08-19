"""Coupon redemption. It only changes state. The caller sends the notice."""

import threading


class AlreadyUsed(Exception):
    """This coupon is already spent. A refusal, not an error."""


_LOCK = threading.Lock()


def redeem(coupons: dict, code: str, user: str) -> dict:
    """Marks a coupon as used and reports what happened."""
    with _LOCK:
        coupon = coupons.get(code)
        if coupon is None:
            raise KeyError(f"no such coupon: {code}")
        if coupon["used"]:
            raise AlreadyUsed(f"coupon already used: {code}")
        coupon["used"] = True
    return {"code": code, "user": user}
