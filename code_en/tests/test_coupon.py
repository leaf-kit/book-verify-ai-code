from datetime import date

import pytest

from reviewshop.coupon import Coupon, rejection_reason

TODAY = date(2026, 8, 18)
OK = Coupon(expires_on=date(2026, 12, 31), min_order=10_000)


def test_usable_means_none():
    assert rejection_reason(OK, 20_000, TODAY) is None


def test_the_refusal_comes_back_as_a_sentence():
    used = Coupon(date(2026, 12, 31), 10_000, used=True)
    gone = Coupon(date(2026, 8, 17), 10_000)
    assert rejection_reason(used, 20_000, TODAY) == "already used"
    assert rejection_reason(gone, 20_000, TODAY) == "expired"
    assert rejection_reason(OK, 9_999, TODAY) == "below the minimum order"


def test_the_expiry_day_itself_still_works():
    today_expiry = Coupon(TODAY, 10_000)
    assert rejection_reason(today_expiry, 20_000, TODAY) is None


def test_corrupt_data_travels_upward():
    broken = Coupon("2026-12-31", 10_000)
    with pytest.raises(TypeError):
        rejection_reason(broken, 20_000, TODAY)
