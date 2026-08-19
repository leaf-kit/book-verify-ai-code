"""Delivery date in business days."""

from datetime import date, timedelta

WEEKEND = (5, 6)


def delivery_date(ordered_on: date, business_days: int) -> date:
    """Counts from the day after the order and returns N business days later.

    It knows nothing about holidays. The caller handles those.
    """
    if business_days < 0:
        raise ValueError("business days cannot be negative")

    day, counted = ordered_on, 0
    while counted < business_days:
        day += timedelta(days=1)
        if day.weekday() not in WEEKEND:
            counted += 1
    return day
