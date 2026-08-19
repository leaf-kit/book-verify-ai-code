from decimal import Decimal

import pytest

from reviewshop.pricing import final_price, order_label


def test_a_rate_of_zero_means_no_discount():
    assert final_price(10_000, Decimal("0")) == 10_000
    assert final_price(10_000, None) == 9_000


def test_the_result_lands_on_a_whole_won():
    got = final_price(9_990, Decimal("0.15"))
    assert got == 8_492
    assert isinstance(got, int)


def test_a_rate_outside_the_range_is_refused():
    with pytest.raises(ValueError):
        final_price(10_000, Decimal("1.5"))


def test_unknown_and_zero_are_said_differently():
    assert order_label(None) == "not counted yet"
    assert order_label(0) == "no orders"
    assert order_label(3) == "3 orders"
