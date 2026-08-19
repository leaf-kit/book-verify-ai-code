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
    base_points = (purchase_amount / 10000) * 100

    if purchase_amount > 100000:
        multiplier = 2.0
    elif purchase_amount > 50000:
        multiplier = 1.5
    else:
        multiplier = 1.0

    return int(base_points * multiplier)
