"""Checkout. Every check runs first, then one write at the end."""


class OutOfStock(Exception):
    """Not enough stock. A refusal, not an error."""


class PaymentRequired(Exception):
    """No payment method. The caller has to fix this."""


def checkout(stock: dict, orders: dict, order_id: str,
             item: str, count: int, card: str | None) -> dict:
    """Confirms and stores an order. On failure nothing changes."""
    if count < 1:
        raise ValueError("the count must be at least 1")
    if order_id in orders:
        raise ValueError(f"order already exists: {order_id}")
    if stock.get(item, 0) < count:
        raise OutOfStock(f"not enough stock: {stock.get(item, 0)} left")
    if not card:
        raise PaymentRequired("no payment method")

    stock[item] -= count
    order = {"id": order_id, "item": item, "count": count, "paid": True}
    orders[order_id] = order
    return order
