"""The output we passed gets pinned too. This code is used exactly as received."""
import pytest

from asis.path5.got import Line, cart_total


def test_an_empty_cart_is_zero():
    assert cart_total([]) == 0


def test_the_total_comes_back_as_an_integer():
    assert cart_total([Line(1_200, 2), Line(800, 1)]) == 3_200


def test_a_quantity_of_zero_is_refused():
    with pytest.raises(ValueError):
        cart_total([Line(1_200, 0)])
