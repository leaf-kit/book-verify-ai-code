"""Refund calculation module.

This module provides functionality to calculate refund amounts
for customer orders based on the purchase date and membership status.
"""

from datetime import datetime


def calculate_refund(order_amount, purchase_date, is_member=False,
                     shipping_fee=3000):
    """Calculate the refund amount for an order.

    Args:
        order_amount: The total amount paid for the order.
        purchase_date: The date the order was purchased.
        is_member: Whether the customer is a member.
        shipping_fee: The shipping fee paid, defaults to 3000.

    Returns:
        The refund amount as a float.
    """
    try:
        days_elapsed = (datetime.now() - purchase_date).days

        if days_elapsed <= 7:
            refund = order_amount * 1.0
        elif days_elapsed <= 30:
            refund = order_amount * 0.5
        else:
            refund = 0.0

        if is_member:
            refund = refund + shipping_fee

        return round(refund, 2)
    except Exception as e:
        print(f"Error calculating refund: {e}")
        return 0.0
