"""Shipping fee by grade. The policy was pulled out into a table."""

FEE_BY_GRADE = {
    "basic": 3_000,
    "gold": 1_500,
    "platinum": 0,
}


def shipping_fee(grade: str) -> int:
    """An unknown grade is refused. No quiet fallback to a default."""
    if grade not in FEE_BY_GRADE:
        raise ValueError(f"unknown grade: {grade}")
    return FEE_BY_GRADE[grade]
