"""Shipping fee. The right version and the wrong one sit side by side."""

FREE_FROM = 30_000
FEE = 3_000


def shipping_fee(subtotal):
    """Free at the threshold and above. This is the right version."""
    return 0 if subtotal >= FREE_FROM else FEE


def shipping_fee_buggy(subtotal):
    """One step off at the edge. The threshold itself is not free."""
    return 0 if subtotal > FREE_FROM else FEE
