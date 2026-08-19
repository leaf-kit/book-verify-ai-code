from datetime import date

import pytest

from reviewshop.money import Money
from reviewshop.refund import refund_amount

BOUGHT = date(2026, 3, 1)
PAID = Money(50_000)
SHIP = Money(3_000)


def call(day, member=False):
    return refund_amount(PAID, BOUGHT, date(2026, 3, day), member, SHIP).won


def test_within_seven_days_is_the_full_amount():
    assert call(2) == 50_000
    assert call(8) == 50_000          # March 8 is exactly day seven


def test_within_thirty_days_is_half():
    assert call(9) == 25_000
    assert call(31) == 25_000


def test_past_thirty_days_is_nothing():
    over = refund_amount(PAID, BOUGHT, date(2026, 4, 1), False, SHIP)
    assert over.won == 0


def test_members_get_the_shipping_back_too():
    assert call(2, member=True) == 53_000


def test_a_zero_refund_carries_no_shipping():
    later = refund_amount(PAID, BOUGHT, date(2026, 5, 1), True, SHIP)
    assert later.won == 0


def test_a_date_before_the_purchase_is_refused():
    with pytest.raises(ValueError):
        refund_amount(PAID, BOUGHT, date(2026, 2, 28), False, SHIP)
