"""Order status. Impossible combinations are not waved through."""


def order_status(paid: bool, shipped: bool, cancelled: bool) -> str:
    """Returns the order status. Nonsense combinations raise."""
    if shipped and not paid:
        raise ValueError("order shipped without payment")
    if cancelled:
        return "cancelled"
    if shipped:
        return "shipping"
    if paid:
        return "paid"
    return "awaiting payment"
