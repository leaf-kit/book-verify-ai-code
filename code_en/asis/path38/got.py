"""Price and label helpers."""

DEFAULT_DISCOUNT = 0.1


def final_price(price, settings):
    """Apply the user's discount rate to the price."""
    rate = settings.get("discount_rate")
    if not rate:
        rate = DEFAULT_DISCOUNT
    return price * (1 - rate)


def order_label(count=None):
    """Return a label for the order count."""
    if not count:
        return "no orders"
    return f"{count} orders"
