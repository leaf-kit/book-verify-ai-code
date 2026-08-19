"""Refund policy (from the vague spec)."""

from datetime import date


def calculate_refund(order, today=None):
    """Calculate the refund amount based on the refund policy."""
    if today is None:
        today = date.today()

    days = (today - order["ordered_at"]).days
    amount = order["amount"]

    if days <= 7:
        refund = amount
    elif days <= 30:
        refund = amount * 0.5
    else:
        refund = 0

    if order.get("grade") in ("gold", "platinum"):
        refund = refund * 1.1

    if order.get("shipped"):
        refund = refund - 3000

    return max(refund, 0)
