"""등급별 배송비. 정책을 표로 뺐다."""

FEE_BY_GRADE = {
    "일반": 3_000,
    "우수": 1_500,
    "최우수": 0,
}


def shipping_fee(grade: str) -> int:
    """모르는 등급은 거부한다. 조용히 기본값을 쓰지 않는다."""
    if grade not in FEE_BY_GRADE:
        raise ValueError(f"모르는 등급이다: {grade}")
    return FEE_BY_GRADE[grade]
