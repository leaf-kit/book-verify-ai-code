"""Shipping fee by grade."""


def shipping_fee(grade: str) -> int:
    if grade == "basic":
        return 3000
    elif grade == "gold":
        return 1500
    elif grade == "platinum":
        return 0
    else:
        return 3000
