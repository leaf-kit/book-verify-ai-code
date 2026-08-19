from decimal import Decimal

import pytest

from reviewshop.cart_total import MEMBER_DISCOUNT_FROM, cart_total

ITEMS = [{"price": 10_000, "qty": 2}]


def test_쿠폰이_없으면_합계_그대로():
    assert cart_total(ITEMS) == 20_000


def test_쿠폰율_범위를_벗어나면_거부한다():
    with pytest.raises(ValueError):
        cart_total(ITEMS, coupon_rate=Decimal("1.5"))
    with pytest.raises(ValueError):
        cart_total(ITEMS, coupon_rate=Decimal("-0.1"))


def test_회원_할인_기준값_자신도_받는다():
    exact = [{"price": MEMBER_DISCOUNT_FROM, "qty": 1}]
    assert cart_total(exact, member=True) == MEMBER_DISCOUNT_FROM - 1_000


def test_항목에_price_가_없으면_터진다():
    with pytest.raises(KeyError):
        cart_total([{"qty": 1}])
