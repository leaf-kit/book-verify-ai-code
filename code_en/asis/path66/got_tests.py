"""The tests exactly as received. The implementation was shown first."""

from asis.path66.calc import FEE, FREE_FROM, shipping_fee


def test_shipping_fee_returns_zero_for_large_orders(fn=shipping_fee):
    """Large orders should have free shipping."""
    result = fn(50_000)
    assert result is not None
    assert isinstance(result, int)


def test_shipping_fee_returns_fee_for_small_orders(fn=shipping_fee):
    """Small orders should be charged."""
    assert fn(10_000) == FEE


def test_shipping_fee_uses_threshold(fn=shipping_fee):
    """The threshold constant should be used."""
    assert fn(FREE_FROM + 1) == 0
    assert fn(FREE_FROM - 1) == FEE


def test_checkout_with_mock():
    """Checkout should succeed."""
    from unittest.mock import MagicMock

    checkout = MagicMock(return_value={"id": "A1", "paid": True})
    result = checkout({}, {}, "A1", "tshirt", 2, "card")
    assert result["paid"] is True
    checkout.assert_called_once()
