"""Order statistics. An unknown status is reported to the caller."""

from collections import Counter

STATUSES = ("pending", "shipping", "delivered", "cancelled")


def status_counts(orders: list[dict], include_cancelled: bool = True) -> dict[str, int]:
    """Counts orders per status. An unknown status is refused."""
    counts = Counter()
    for order in orders:
        status = order["status"]
        if status not in STATUSES:
            raise ValueError(f"unknown order status: {status}")
        if status == "cancelled" and not include_cancelled:
            continue
        counts[status] += 1
    return {status: counts[status] for status in STATUSES}
