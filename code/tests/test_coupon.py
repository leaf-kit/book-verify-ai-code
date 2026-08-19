from datetime import date

import pytest

from reviewshop.coupon import Coupon, rejection_reason

TODAY = date(2026, 8, 18)
OK = Coupon(expires_on=date(2026, 12, 31), min_order=10_000)


def test_쓸_수_있으면_None():
    assert rejection_reason(OK, 20_000, TODAY) is None


def test_거절_이유가_문장으로_나온다():
    used = Coupon(date(2026, 12, 31), 10_000, used=True)
    gone = Coupon(date(2026, 8, 17), 10_000)
    assert rejection_reason(used, 20_000, TODAY) == "이미 쓴 쿠폰"
    assert rejection_reason(gone, 20_000, TODAY) == "만료된 쿠폰"
    assert rejection_reason(OK, 9_999, TODAY) == "최소 주문 금액 미달"


def test_만료일_당일은_쓸_수_있다():
    today_expiry = Coupon(TODAY, 10_000)
    assert rejection_reason(today_expiry, 20_000, TODAY) is None


def test_망가진_자료는_위로_올라간다():
    broken = Coupon("2026-12-31", 10_000)
    with pytest.raises(TypeError):
        rejection_reason(broken, 20_000, TODAY)
