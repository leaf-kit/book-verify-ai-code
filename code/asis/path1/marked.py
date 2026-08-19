"""Point calculation for purchase amounts."""


def calculate_points(purchase_amount: int) -> int:
    """Calculate reward points for a given purchase amount.

    Points are awarded at a base rate of 100 points per 10,000 won,
    with multipliers applied for higher purchase amounts.

    Args:
        purchase_amount: The total purchase amount in won.

    Returns:
        The number of points earned, as an integer.
    """
    base_points = (purchase_amount / 10000) * 100  # <-- 나눗셈. 9,999원이 0.9가 된다

    if purchase_amount > 100000:  # <-- 10만원 정확히는 안 들어온다
        multiplier = 2.0
    elif purchase_amount > 50000:  # <-- 5만원도 마찬가지
        multiplier = 1.5
    else:
        multiplier = 1.0

    return int(base_points * multiplier)  # <-- 버림. 소수가 여기까지 살아 온다
