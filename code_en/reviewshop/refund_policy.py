"""Refund policy. Copied straight from the tightened spec."""

from datetime import date

FULL_DAYS = 7
HALF_DAYS = 30


def refund_amount(amount: int, ordered_on: date, today: date) -> int:
    """Turns one order into a refund. Grade and shipping are not known here."""
    if amount < 0:
        raise ValueError("the amount cannot be negative")
    if today < ordered_on:
        raise ValueError("the order date cannot be later than today")

    days = (today - ordered_on).days
    if days <= FULL_DAYS:
        return amount
    if days <= HALF_DAYS:
        return amount // 2
    return 0
