import pytest

from reviewshop.inventory import take_stock


def test_a_normal_removal():
    stock = {"apple": 3}
    take_stock(stock, "apple", 2)
    assert stock["apple"] == 1


def test_a_negative_count_cannot_add_stock():
    stock = {"apple": 3}
    with pytest.raises(ValueError):
        take_stock(stock, "apple", -5)
    assert stock["apple"] == 3


def test_unknown_item_and_short_stock_are_kept_apart():
    stock = {"apple": 1}
    with pytest.raises(KeyError):
        take_stock(stock, "banana", 1)
    with pytest.raises(ValueError):
        take_stock(stock, "apple", 2)
