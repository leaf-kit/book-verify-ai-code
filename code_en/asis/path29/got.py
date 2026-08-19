"""Order status helpers."""


def order_status(paid, shipped, cancelled):
    """Return the current status of an order."""
    if cancelled:
        return "cancelled"
    if paid and shipped:
        return "shipping"
    if paid:
        return "paid"
    return "awaiting payment"


def shippable(orders, warehouse=None):
    """Return orders that can be shipped."""
    result = []
    for order in orders:
        if order.get("paid") and not order.get("cancelled"):
            if warehouse is None or order.get("warehouse") == warehouse:
                result.append(order)
    return result
