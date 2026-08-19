"""Written by a person. In a hurry. It passed review."""


def apply_discount(price, rate):
    return int(price * (1 - rate))


def split_name(full):
    first, last = full.split(" ")
    return first, last
