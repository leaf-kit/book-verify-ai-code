"""배송비. 저장소의 다른 파일과 같은 모양으로 맞췄다."""

BASE_FEE = 3_000
FREE_FROM = 50_000
REMOTE_SURCHARGE = 3_000
REMOTE_AREAS = ("제주", "울릉")


def shipping_fee(amount: int, region: str) -> int:
    """주문 금액과 지역을 배송비로 바꾼다. 원 단위 정수다."""
    if amount < 0:
        raise ValueError(f"금액은 음수가 될 수 없다: {amount}")
    if amount >= FREE_FROM:
        return 0
    if any(area in region for area in REMOTE_AREAS):
        return BASE_FEE + REMOTE_SURCHARGE
    return BASE_FEE
