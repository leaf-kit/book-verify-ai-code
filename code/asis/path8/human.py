"""사람이 쓴 것. 급했다. 리뷰에서 통과했다."""


def apply_discount(price, rate):
    return int(price * (1 - rate))


def split_name(full):
    first, last = full.split(" ")
    return first, last
