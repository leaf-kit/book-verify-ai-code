"""주문 통계. 모르는 상태는 부르는 쪽에 알린다."""

from collections import Counter

STATUSES = ("pending", "shipping", "delivered", "cancelled")


def status_counts(orders: list[dict], include_cancelled: bool = True) -> dict[str, int]:
    """상태별 주문 수를 센다. 모르는 상태가 있으면 거부한다."""
    counts = Counter()
    for order in orders:
        status = order["status"]
        if status not in STATUSES:
            raise ValueError(f"모르는 주문 상태다: {status}")
        if status == "cancelled" and not include_cancelled:
            continue
        counts[status] += 1
    return {status: counts[status] for status in STATUSES}
