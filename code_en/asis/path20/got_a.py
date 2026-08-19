"""Point redemption service."""

from typing import Optional


class PointService:
    """Service for managing user points."""

    def __init__(self, db=None):
        self.db = db
        self.cache = {}

    def use_points(self, user_id: str, amount: int) -> Optional[int]:
        """Use points for a user.

        Args:
            user_id: The user id.
            amount: The amount of points to use.

        Returns:
            The remaining balance, or None if the operation failed.
        """
        balance = self.cache.get(user_id, 0)
        if balance < amount:
            return None
        self.cache[user_id] = balance - amount
        return self.cache[user_id]
