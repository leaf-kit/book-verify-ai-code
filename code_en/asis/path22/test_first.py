"""The tests arrived first. They stayed as received and the code matched them."""
import pytest

from asis.path22.got import final_amount


def test_with_no_coupon_shipping_is_added_to_the_subtotal():
    assert final_amount(20_000) == 23_000


def test_shipping_is_judged_on_the_amount_after_the_coupon():
    assert final_amount(35_000, 10_000) == 28_000


def test_the_threshold_itself_ships_free():
    assert final_amount(30_000) == 30_000


def test_a_coupon_larger_than_the_subtotal_stops_at_the_subtotal():
    assert final_amount(10_000, 50_000) == 3_000


def test_a_negative_subtotal_is_refused():
    with pytest.raises(ValueError):
        final_amount(-1)
