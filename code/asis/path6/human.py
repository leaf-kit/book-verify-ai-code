"""같은 요구를 받은 사람이 쓴 것. 다듬지 않았다."""


def take(stock, item, n):
    if stock[item] < n:
        raise ValueError("재고 부족")
    stock[item] -= n
