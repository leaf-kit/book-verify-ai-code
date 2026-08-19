"""Delivery date calculation."""

from datetime import datetime, timedelta


def get_delivery_date(order_date=None, business_days=3):
    """Calculate the delivery date from the order date.

    Args:
        order_date: The order date. Defaults to today.
        business_days: Number of business days. Defaults to 3.

    Returns:
        The estimated delivery date.
    """
    if order_date is None:
        order_date = datetime.now()

    delivery = order_date
    days_added = 0
    while days_added < business_days:
        delivery = delivery + timedelta(days=1)
        if delivery.weekday() < 5:
            days_added += 1

    return delivery
