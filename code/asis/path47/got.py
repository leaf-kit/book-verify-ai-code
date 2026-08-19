"""Order statistics utilities."""

import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

VALID_STATUSES = ["pending", "shipping", "delivered", "cancelled"]


class OrderStatisticsCalculator:
    """Calculates statistics for a collection of orders."""

    def __init__(self, orders: Optional[List[Dict[str, Any]]] = None,
                 include_cancelled: bool = True):
        self.orders = orders if orders is not None else []
        self.include_cancelled = include_cancelled

    def _is_valid_order(self, order: Dict[str, Any]) -> bool:
        """Check whether the given order should be counted."""
        if not isinstance(order, dict):
            return False
        status = order.get("status")
        if status not in VALID_STATUSES:
            logger.warning(f"unknown status: {status}")
            return False
        if status == "cancelled" and not self.include_cancelled:
            return False
        return True

    def calculate_status_counts(self) -> Dict[str, int]:
        """Calculate the number of orders per status."""
        try:
            counts = {}
            for status in VALID_STATUSES:
                counts[status] = 0
            for order in self.orders:
                if self._is_valid_order(order):
                    status = order.get("status")
                    counts[status] = counts[status] + 1
            return counts
        except Exception as e:
            logger.error(f"failed to calculate: {e}")
            return {}
