from decimal import Decimal

import pytest

from reviewshop.cart_total import MEMBER_DISCOUNT_FROM, cart_total

ITEMS = [{"price": 10_000, "qty": 2}]


def test_with_no_coupon_the_total_is_unchanged():
    assert cart_total(ITEMS) == 20_000


def test_a_coupon_rate_outside_the_range_is_refused():
    with pytest.raises(ValueError):
        cart_total(ITEMS, coupon_rate=Decimal("1.5"))
    with pytest.raises(ValueError):
        cart_total(ITEMS, coupon_rate=Decimal("-0.1"))


def test_the_member_threshold_itself_qualifies():
    exact = [{"price": MEMBER_DISCOUNT_FROM, "qty": 1}]
    assert cart_total(exact, member=True) == MEMBER_DISCOUNT_FROM - 1_000


def test_an_item_without_a_price_blows_up():
    with pytest.raises(KeyError):
        cart_total([{"qty": 1}])
