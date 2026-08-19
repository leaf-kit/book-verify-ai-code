from datetime import date

import pytest

from asis.path15.got_b import delivery_date


def test_금요일_주문은_주말을_건너뛴다():
    assert delivery_date(date(2026, 8, 21), 3) == date(2026, 8, 26)


def test_0일이면_주문일_그대로():
    assert delivery_date(date(2026, 8, 21), 0) == date(2026, 8, 21)


def test_음수는_거부한다():
    with pytest.raises(ValueError):
        delivery_date(date(2026, 8, 21), -1)
