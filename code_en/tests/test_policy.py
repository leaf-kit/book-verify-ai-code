import pytest

from reviewshop.policy import FREE_SHIPPING_FROM, shipping_fee, shipping_message


def test_the_threshold_itself_ships_free():
    assert shipping_fee(FREE_SHIPPING_FROM) == 0
    assert shipping_fee(FREE_SHIPPING_FROM - 1) == 3_000


def test_the_page_and_the_checkout_read_the_same_threshold():
    for subtotal in (0, 29_999, 30_000, 50_000):
        free_by_fee = shipping_fee(subtotal) == 0
        free_by_message = shipping_message(subtotal) == "free shipping"
        assert free_by_fee == free_by_message


def test_a_negative_subtotal_is_refused():
    with pytest.raises(ValueError):
        shipping_fee(-1)
