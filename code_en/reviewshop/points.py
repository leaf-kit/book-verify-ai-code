"""Reward points. The edges were written out in words before any code."""

POINT_UNIT = 10_000        # for every this much spent
POINT_PER_UNIT = 100       # award this many
BONUS_TIERS = (            # (spend at least this, multiply by this)
    (100_000, 2),
    (50_000, 3),           # 1.5x split into 3/2 so it stays integer
)


def points_for(amount: int) -> int:
    """Points for a purchase. Anything under one unit is dropped."""
    if amount < 0:
        raise ValueError("purchase amount cannot be negative")

    base = (amount // POINT_UNIT) * POINT_PER_UNIT
    if amount >= BONUS_TIERS[0][0]:
        return base * 2
    if amount >= BONUS_TIERS[1][0]:
        return base * 3 // 2
    return base
