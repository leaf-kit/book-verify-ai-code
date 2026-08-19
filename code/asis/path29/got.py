"""Order status helpers."""


def order_status(paid, shipped, cancelled):
    """Return the current status of an order."""
    if cancelled:
        return "취소됨"
    if paid and shipped:
        return "배송중"
    if paid:
        return "결제완료"
    return "결제대기"


def shippable(orders, warehouse=None):
    """Return orders that can be shipped."""
    result = []
    for order in orders:
        if order.get("paid") and not order.get("cancelled"):
            if warehouse is None or order.get("warehouse") == warehouse:
                result.append(order)
    return result
