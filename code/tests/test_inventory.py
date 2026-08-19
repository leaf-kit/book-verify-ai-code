import pytest

from reviewshop.inventory import take_stock


def test_정상적으로_뺀다():
    stock = {"apple": 3}
    take_stock(stock, "apple", 2)
    assert stock["apple"] == 1


def test_음수는_재고를_늘리지_못한다():
    stock = {"apple": 3}
    with pytest.raises(ValueError):
        take_stock(stock, "apple", -5)
    assert stock["apple"] == 3


def test_없는_상품과_부족한_재고를_가른다():
    stock = {"apple": 1}
    with pytest.raises(KeyError):
        take_stock(stock, "banana", 1)
    with pytest.raises(ValueError):
        take_stock(stock, "apple", 2)
