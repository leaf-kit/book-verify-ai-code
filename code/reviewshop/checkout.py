"""결제 처리. 검사를 먼저 다 하고 쓰기는 마지막에 한 번에 한다."""


class OutOfStock(Exception):
    """재고가 모자란다. 거절이지 오류가 아니다."""


class PaymentRequired(Exception):
    """결제 수단이 없다. 부르는 쪽이 고쳐야 한다."""


def checkout(stock: dict, orders: dict, order_id: str,
             item: str, count: int, card: str | None) -> dict:
    """주문을 확정하고 저장한다. 실패하면 아무것도 안 바뀐다."""
    if count < 1:
        raise ValueError("수량은 1개 이상이어야 한다")
    if order_id in orders:
        raise ValueError(f"이미 있는 주문이다: {order_id}")
    if stock.get(item, 0) < count:
        raise OutOfStock(f"재고 부족: {stock.get(item, 0)}개 남음")
    if not card:
        raise PaymentRequired("결제 수단이 없다")

    stock[item] -= count
    order = {"id": order_id, "item": item, "count": count, "paid": True}
    orders[order_id] = order
    return order
