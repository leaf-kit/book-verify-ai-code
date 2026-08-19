from datetime import date, timedelta

import pytest

from reviewshop.refund_policy import refund_amount

TODAY = date(2026, 8, 19)


def days_ago(n):
    return TODAY - timedelta(days=n)


def test_스펙이_적은_네_경계():
    assert refund_amount(50_000, days_ago(7), TODAY) == 50_000
    assert refund_amount(50_000, days_ago(8), TODAY) == 25_000
    assert refund_amount(50_000, days_ago(30), TODAY) == 25_000
    assert refund_amount(50_000, days_ago(31), TODAY) == 0


def test_원_단위_정수로_나온다():
    got = refund_amount(9_999, days_ago(10), TODAY)
    assert got == 4_999
    assert isinstance(got, int)


def test_스펙이_적은_실패():
    with pytest.raises(ValueError):
        refund_amount(-1, days_ago(1), TODAY)
    with pytest.raises(ValueError):
        refund_amount(50_000, TODAY + timedelta(days=1), TODAY)
