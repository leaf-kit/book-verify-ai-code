import pytest

from reviewshop.checkout import OutOfStock, PaymentRequired, checkout


def test_정상_주문은_재고를_깎고_저장한다():
    stock, orders = {"티셔츠": 5}, {}
    order = checkout(stock, orders, "A1", "티셔츠", 2, card="x")
    assert stock["티셔츠"] == 3
    assert orders["A1"]["paid"] is True
    assert order["count"] == 2


def test_카드가_없으면_아무것도_안_바뀐다():
    stock, orders = {"티셔츠": 5}, {}
    with pytest.raises(PaymentRequired):
        checkout(stock, orders, "A1", "티셔츠", 2, card=None)
    assert stock["티셔츠"] == 5
    assert orders == {}


def test_재고_부족과_결제_실패는_다른_예외다():
    stock, orders = {"티셔츠": 1}, {}
    with pytest.raises(OutOfStock):
        checkout(stock, orders, "A1", "티셔츠", 2, card="x")
    with pytest.raises(PaymentRequired):
        checkout(stock, orders, "A2", "티셔츠", 1, card="")
