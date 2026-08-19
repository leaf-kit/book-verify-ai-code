"""Coupon check. A refusal and an error are two different things."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Coupon:
    expires_on: date
    min_order: int
    used: bool = False


def rejection_reason(coupon: Coupon, order_total: int,
                     today: date) -> str | None:
    """Returns the reason it cannot be used, or None if it can.

    Corrupt coupon data is not caught here. It is raised upward.
    """
    if coupon.used:
        return "already used"
    if today > coupon.expires_on:
        return "expired"
    if order_total < coupon.min_order:
        return "below the minimum order"
    return None
