import pytest

from reviewshop.order import order_status


def test_seven_of_the_eight_combinations():
    assert order_status(False, False, False) == "awaiting payment"
    assert order_status(True, False, False) == "paid"
    assert order_status(True, True, False) == "shipping"
    assert order_status(True, False, True) == "cancelled"
    assert order_status(True, True, True) == "cancelled"
    assert order_status(False, False, True) == "cancelled"


def test_shipped_without_payment_is_refused():
    with pytest.raises(ValueError):
        order_status(False, True, False)
    with pytest.raises(ValueError):
        order_status(False, True, True)
