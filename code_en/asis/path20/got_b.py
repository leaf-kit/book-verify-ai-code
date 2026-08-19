"""Spending points."""


def use_points(balance: int, amount: int) -> int:
    """Subtracts the spend from the balance and returns what is left."""
    if amount < 1:
        raise ValueError("points spent must be at least 1")
    if amount > balance:
        raise ValueError(f"not enough points: balance {balance}, spend {amount}")
    return balance - amount
