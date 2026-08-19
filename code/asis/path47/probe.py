"""같은 일을 하는 두 코드의 크기를 잰다."""

from collections import Counter

from asis.path47.got import OrderStatisticsCalculator

orders = [
    {"status": "pending"}, {"status": "shipping"},
    {"status": "pending"}, {"status": "cancelled"},
]

got = OrderStatisticsCalculator(orders).calculate_status_counts()
print("받은 코드 결과 ", got)
print("한 줄로 쓰면   ", dict(Counter(o["status"] for o in orders)))
print()
print("받은 코드      ", "43줄, 클래스 하나, 메서드 셋, 인자 둘")
print("다시 쓴 코드   ", "9줄, 함수 하나, 인자 둘")
