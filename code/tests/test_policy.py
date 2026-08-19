import pytest

from reviewshop.policy import FREE_SHIPPING_FROM, shipping_fee, shipping_message


def test_기준값_자신은_무료다():
    assert shipping_fee(FREE_SHIPPING_FROM) == 0
    assert shipping_fee(FREE_SHIPPING_FROM - 1) == 3_000


def test_화면과_결제가_같은_기준을_쓴다():
    for subtotal in (0, 29_999, 30_000, 50_000):
        free_by_fee = shipping_fee(subtotal) == 0
        free_by_message = shipping_message(subtotal) == "무료배송"
        assert free_by_fee == free_by_message


def test_음수는_거부한다():
    with pytest.raises(ValueError):
        shipping_fee(-1)
