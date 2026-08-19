"""Stock. Unknown items and negative counts are both refused."""


def take_stock(stock: dict[str, int], item: str, count: int) -> None:
    """Removes count units. Raises if it cannot."""
    if count < 1:
        raise ValueError("the count to remove must be at least 1")
    if item not in stock:
        raise KeyError(f"no such item: {item}")
    if stock[item] < count:
        raise ValueError(f"not enough stock: {stock[item]} left")
    stock[item] -= count
