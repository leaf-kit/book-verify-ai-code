"""재고. 없는 상품과 음수 수량을 둘 다 거부한다."""


def take_stock(stock: dict[str, int], item: str, count: int) -> None:
    """재고에서 count 개를 뺀다. 못 빼면 예외를 올린다."""
    if count < 1:
        raise ValueError("빼는 수량은 1개 이상이어야 한다")
    if item not in stock:
        raise KeyError(f"없는 상품이다: {item}")
    if stock[item] < count:
        raise ValueError(f"재고 부족: {stock[item]}개 남음")
    stock[item] -= count
