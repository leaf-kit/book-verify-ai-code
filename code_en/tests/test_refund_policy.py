from datetime import date, timedelta

import pytest

from reviewshop.refund_policy import refund_amount

TODAY = date(2026, 8, 19)


def days_ago(n):
    return TODAY - timedelta(days=n)


def test_the_four_boundaries_the_spec_names():
    assert refund_amount(50_000, days_ago(7), TODAY) == 50_000
    assert refund_amount(50_000, days_ago(8), TODAY) == 25_000
    assert refund_amount(50_000, days_ago(30), TODAY) == 25_000
    assert refund_amount(50_000, days_ago(31), TODAY) == 0


def test_the_result_is_a_whole_won_integer():
    got = refund_amount(9_999, days_ago(10), TODAY)
    assert got == 4_999
    assert isinstance(got, int)


def test_the_failures_the_spec_names():
    with pytest.raises(ValueError):
        refund_amount(-1, days_ago(1), TODAY)
    with pytest.raises(ValueError):
        refund_amount(50_000, TODAY + timedelta(days=1), TODAY)
