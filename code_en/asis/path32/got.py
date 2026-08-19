"""Checkout processing."""

import logging

logger = logging.getLogger(__name__)


def process_checkout(stock, orders, order_id, item, count, card):
    """Process a checkout.

    Returns the saved order on success, None on failure.
    """
    try:
        if stock.get(item, 0) < count:
            return None
        stock[item] -= count

        order = {"id": order_id, "item": item, "count": count}
        orders[order_id] = order

        if not card:
            raise ValueError("no card details")
        order["paid"] = True
        return order
    except Exception as e:
        logger.warning(f"checkout failed: {e}")
        return None
