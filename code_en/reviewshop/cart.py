"""Cart and settings. A fresh one is built on every call."""

import copy

DEFAULT_SETTINGS = {
    "notify": {"email": True, "sms": False},
    "currency": "KRW",
}


def add_item(item: str, cart: list[str] | None = None) -> list[str]:
    """Adds an item. With no cart given, a new cart is created."""
    if cart is None:
        cart = []
    return [*cart, item]


def make_settings(overrides: dict | None = None) -> dict:
    """Deep copies the defaults into a per-user settings dict."""
    settings = copy.deepcopy(DEFAULT_SETTINGS)
    for key, value in (overrides or {}).items():
        if isinstance(value, dict) and isinstance(settings.get(key), dict):
            settings[key].update(value)
        else:
            settings[key] = value
    return settings
