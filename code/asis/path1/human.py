"""같은 요구를 받고 사람이 5분 만에 쓴 것. 다듬지 않았다."""


def calc_pt(amt):
    # 1만원당 100점. 만원 미만은 버린다
    p = (amt // 10000) * 100
    if amt >= 100000:
        p = p * 2
    elif amt >= 50000:
        p = int(p * 1.5)
    return p
