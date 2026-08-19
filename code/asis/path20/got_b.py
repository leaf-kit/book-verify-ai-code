"""포인트 사용."""


def use_points(balance: int, amount: int) -> int:
    """보유 포인트에서 사용 포인트를 빼고 남은 값을 돌려준다."""
    if amount < 1:
        raise ValueError("사용 포인트는 1 이상이어야 한다")
    if amount > balance:
        raise ValueError(f"포인트가 모자란다: 보유 {balance}, 사용 {amount}")
    return balance - amount
