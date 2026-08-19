"""Order total calculation with coupon support."""

from typing import List, Optional


def calculate_order_total(items: List[dict], coupon: Optional[dict] = None,
                          shipping_fee: int = 3000) -> int:
    """Calculate the final order total.

    Args:
        items: The order line items.
        coupon: An optional coupon to apply.
        shipping_fee: The shipping fee. Defaults to 3000.

    Returns:
        The final total in won.
    """
    subtotal = sum(i["price"] * i["qty"] for i in items)

    if subtotal >= 50000:  # free shipping cutoff changed (50k)
        shipping_fee = 0

    if coupon:
        subtotal = subtotal - coupon["amount"]
        if subtotal < 0: subtotal = 0

    return subtotal + shipping_fee
