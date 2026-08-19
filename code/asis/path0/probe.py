"""받은 그대로의 함수를 안 밟은 갈래로 불러 본다."""

from datetime import datetime, timedelta

from asis.path0.got import calculate_refund

now = datetime.now()


def show(label, *args, **kwargs):
    print(f"{label:26s} {calculate_refund(*args, **kwargs)}")


show("30일 지남, 회원", 50000, now - timedelta(days=60), True)
show("미래에 산 주문", 50000, now + timedelta(days=3), False)
show("3만 3천원, 절반", 33333, now - timedelta(days=20), False)
show("날짜가 문자열", 50000, "2026-03-01", False)
