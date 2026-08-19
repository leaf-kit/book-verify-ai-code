"""Cart total."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    unit_price: int
    quantity: int


def cart_total(lines: list[Line]) -> int:
    """Sum unit_price * quantity for every line. Empty cart is 0."""
    for line in lines:
        if line.quantity < 1:
            raise ValueError("quantity must be at least 1")
    return sum(line.unit_price * line.quantity for line in lines)
