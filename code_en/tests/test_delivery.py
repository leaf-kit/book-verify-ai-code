from datetime import date

import pytest

from asis.path15.got_b import delivery_date


def test_a_friday_order_skips_the_weekend():
    assert delivery_date(date(2026, 8, 21), 3) == date(2026, 8, 26)


def test_zero_days_means_the_order_date_itself():
    assert delivery_date(date(2026, 8, 21), 0) == date(2026, 8, 21)


def test_a_negative_count_is_refused():
    with pytest.raises(ValueError):
        delivery_date(date(2026, 8, 21), -1)
