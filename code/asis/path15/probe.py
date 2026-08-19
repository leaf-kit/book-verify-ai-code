"""같은 상황을 두 결과에 넣어 본다. 2026년 8월 21일은 금요일."""

from datetime import date, datetime

from asis.path15.got_a import get_delivery_date
from asis.path15.got_b import delivery_date

friday_dt, friday = datetime(2026, 8, 21, 23, 40), date(2026, 8, 21)

print("A 반환값 ", get_delivery_date(friday_dt))
print("B 반환값 ", delivery_date(friday, 3))
print("A 음수   ", get_delivery_date(friday_dt, -1).date())
try:
    delivery_date(friday, -1)
except ValueError as e:
    print("B 음수   ", type(e).__name__, e)
print("A 인자없이", type(get_delivery_date()).__name__, "오늘이 들어온다")
