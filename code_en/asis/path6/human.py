"""Written by a person given the same request. Left unpolished."""


def take(stock, item, n):
    if stock[item] < n:
        raise ValueError("not enough stock")
    stock[item] -= n
