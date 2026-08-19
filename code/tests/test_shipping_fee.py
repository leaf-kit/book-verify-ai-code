"""배송비. 경계 두 값과 도서 지역을 본다."""

import pytest

from reviewshop.shipping_fee import shipping_fee


def test_free_from_the_boundary_itself():
    assert shipping_fee(49_999, "서울") == 3_000
    assert shipping_fee(50_000, "서울") == 0


def test_remote_area_pays_the_surcharge():
    assert shipping_fee(10_000, "제주특별자치도") == 6_000
    assert shipping_fee(10_000, "서울") == 3_000


def test_negative_amount_raises():
    with pytest.raises(ValueError):
        shipping_fee(-1, "서울")
