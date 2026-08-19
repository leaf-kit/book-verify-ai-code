from datetime import date

import pytest

from reviewshop.money import Money
from reviewshop.refund import refund_amount

BOUGHT = date(2026, 3, 1)
PAID = Money(50_000)
SHIP = Money(3_000)


def call(day, member=False):
    return refund_amount(PAID, BOUGHT, date(2026, 3, day), member, SHIP).won


def test_이레_안은_전액():
    assert call(2) == 50_000
    assert call(8) == 50_000          # 3월 8일이 딱 7일째다


def test_서른날_안은_절반():
    assert call(9) == 25_000
    assert call(31) == 25_000


def test_서른날을_넘기면_없다():
    over = refund_amount(PAID, BOUGHT, date(2026, 4, 1), False, SHIP)
    assert over.won == 0


def test_회원은_배송비도_받는다():
    assert call(2, member=True) == 53_000


def test_환불이_0원이면_배송비도_없다():
    later = refund_amount(PAID, BOUGHT, date(2026, 5, 1), True, SHIP)
    assert later.won == 0


def test_산_날보다_이르면_거부한다():
    with pytest.raises(ValueError):
        refund_amount(PAID, BOUGHT, date(2026, 2, 28), False, SHIP)
