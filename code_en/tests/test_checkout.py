import pytest

from reviewshop.checkout import OutOfStock, PaymentRequired, checkout


def test_a_good_order_takes_stock_and_stores():
    stock, orders = {"tshirt": 5}, {}
    order = checkout(stock, orders, "A1", "tshirt", 2, card="x")
    assert stock["tshirt"] == 3
    assert orders["A1"]["paid"] is True
    assert order["count"] == 2


def test_with_no_card_nothing_changes():
    stock, orders = {"tshirt": 5}, {}
    with pytest.raises(PaymentRequired):
        checkout(stock, orders, "A1", "tshirt", 2, card=None)
    assert stock["tshirt"] == 5
    assert orders == {}


def test_out_of_stock_and_payment_failure_are_different_exceptions():
    stock, orders = {"tshirt": 1}, {}
    with pytest.raises(OutOfStock):
        checkout(stock, orders, "A1", "tshirt", 2, card="x")
    with pytest.raises(PaymentRequired):
        checkout(stock, orders, "A2", "tshirt", 1, card="")
