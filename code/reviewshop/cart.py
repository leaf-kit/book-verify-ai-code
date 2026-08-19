"""장바구니와 설정. 부를 때마다 새로 만든다."""

import copy

DEFAULT_SETTINGS = {
    "notify": {"email": True, "sms": False},
    "currency": "KRW",
}


def add_item(item: str, cart: list[str] | None = None) -> list[str]:
    """장바구니에 상품을 담는다. 안 주면 새 장바구니를 만든다."""
    if cart is None:
        cart = []
    return [*cart, item]


def make_settings(overrides: dict | None = None) -> dict:
    """기본 설정을 깊게 복사해서 사용자 설정을 만든다."""
    settings = copy.deepcopy(DEFAULT_SETTINGS)
    for key, value in (overrides or {}).items():
        if isinstance(value, dict) and isinstance(settings.get(key), dict):
            settings[key].update(value)
        else:
            settings[key] = value
    return settings
