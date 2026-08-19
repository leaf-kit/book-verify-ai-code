"""포인트 적립. 경계를 말로 옮겨 적은 뒤에 코드로 옮겼다."""

POINT_UNIT = 10_000        # 이 금액마다
POINT_PER_UNIT = 100       # 이만큼 준다
BONUS_TIERS = (            # (이 금액 이상이면, 이 배수)
    (100_000, 2),
    (50_000, 3),           # 1.5배를 정수로 다루려고 3/2 로 쪼갠다
)


def points_for(amount: int) -> int:
    """구매액에 대한 적립 포인트. 만원 미만은 버린다."""
    if amount < 0:
        raise ValueError("구매액은 음수가 될 수 없다")

    base = (amount // POINT_UNIT) * POINT_PER_UNIT
    if amount >= BONUS_TIERS[0][0]:
        return base * 2
    if amount >= BONUS_TIERS[1][0]:
        return base * 3 // 2
    return base
