"""등급별 배송비."""


def shipping_fee(grade: str) -> int:
    if grade == "일반":
        return 3000
    elif grade == "우수":
        return 1500
    elif grade == "최우수":
        return 0
    else:
        return 3000
