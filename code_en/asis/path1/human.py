"""Same request, written by a person in five minutes. Left unpolished."""


def calc_pt(amt):
    # 100 points per 10,000 won. Anything under is dropped
    p = (amt // 10000) * 100
    if amt >= 100000:
        p = p * 2
    elif amt >= 50000:
        p = int(p * 1.5)
    return p
