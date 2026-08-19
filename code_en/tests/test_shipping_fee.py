"""Shipping fee. Two boundary values and one remote region."""

import pytest

from reviewshop.shipping_fee import shipping_fee


def test_free_from_the_boundary_itself():
    assert shipping_fee(49_999, "Seoul") == 3_000
    assert shipping_fee(50_000, "Seoul") == 0


def test_remote_area_pays_the_surcharge():
    assert shipping_fee(10_000, "Jeju Province") == 6_000
    assert shipping_fee(10_000, "Seoul") == 3_000


def test_negative_amount_raises():
    with pytest.raises(ValueError):
        shipping_fee(-1, "Seoul")
