"""Refund amount. First seen in chapter 1, revisited many times after."""

from datetime import date

from reviewshop.money import Money

FULL_DAYS = 7
HALF_DAYS = 30


def refund_amount(paid: Money, bought_on: date, today: date,
                  is_member: bool, shipping: Money) -> Money:
    """Refund in whole won. Nothing owed means zero won."""
    if today < bought_on:
        raise ValueError("cannot compute for a date before the purchase")

    days = (today - bought_on).days
    if days <= FULL_DAYS:
        refund = paid
    elif days <= HALF_DAYS:
        refund = Money(paid.won // 2)
    else:
        refund = Money(0)

    if is_member and refund.won > 0:
        refund = refund + shipping
    return refund
