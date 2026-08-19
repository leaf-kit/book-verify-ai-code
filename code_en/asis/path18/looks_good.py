"""All three passed review. All three have something wrong."""

from typing import Optional


def find_price(catalog: dict[str, int], sku: str) -> int:
    """Return the price of a product."""
    return catalog.get(sku)


def charge(amount: int, card: Optional[str]) -> None:
    """Charge the card. On failure it leaves a friendly message."""
    try:
        if not card:
            raise ValueError("no card details")
        if amount <= 0:
            raise ValueError("the charge amount is not valid")
    except ValueError as e:
        raise ValueError(f"the payment failed: {e}")


def test_find_price():
    """Price lookup test."""
    result = find_price({"A": 1000}, "A")
    assert result is not None
