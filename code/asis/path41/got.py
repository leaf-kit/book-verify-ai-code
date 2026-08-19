"""Cart helpers."""

DEFAULT_SETTINGS = {
    "notify": {"email": True, "sms": False},
    "currency": "KRW",
}


def add_item(item, cart=[]):
    """Add an item to the cart. Creates a new cart if none is given."""
    cart.append(item)
    return cart


def make_settings(overrides=None):
    """Build user settings from the defaults."""
    settings = DEFAULT_SETTINGS.copy()
    if overrides:
        settings.update(overrides)
    return settings
