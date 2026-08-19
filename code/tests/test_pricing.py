from decimal import Decimal

import pytest

from reviewshop.pricing import final_price, order_label


def test_할인율_0은_할인_없음이다():
    assert final_price(10_000, Decimal("0")) == 10_000
    assert final_price(10_000, None) == 9_000


def test_원_단위로_떨어진다():
    got = final_price(9_990, Decimal("0.15"))
    assert got == 8_492
    assert isinstance(got, int)


def test_범위_밖_할인율을_거부한다():
    with pytest.raises(ValueError):
        final_price(10_000, Decimal("1.5"))


def test_없음과_0을_다르게_말한다():
    assert order_label(None) == "아직 세지 않음"
    assert order_label(0) == "주문 없음"
    assert order_label(3) == "3건"
