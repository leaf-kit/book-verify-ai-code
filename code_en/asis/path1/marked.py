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
    base_points = (purchase_amount / 10000) * 100  # <-- true division. 9,999 -> 0.9

    if purchase_amount > 100000:  # <-- exactly 100,000 does not get in
        multiplier = 2.0
    elif purchase_amount > 50000:  # <-- same for exactly 50,000
        multiplier = 1.5
    else:
        multiplier = 1.0

    return int(base_points * multiplier)  # <-- truncation. the fraction got here
