"""같은 요구를 받은 동료가 쓴 것. 다듬지 않았다."""

import re


def nums(s):
    return [int(x) for x in re.findall(r"\d+", s)]


def chunks(xs, n):
    if n < 1:
        raise ValueError("n은 1 이상")
    return [xs[i:i + n] for i in range(0, len(xs), n)]


def ext(name):
    # 점이 없으면 확장자도 없다
    if "." not in name:
        return ""
    return name.rsplit(".", 1)[1].lower()


def mmss(sec):
    return f"{sec // 60}:{sec % 60:02d}"
