"""Puts the same situation to both results. 21 August 2026 is a Friday."""

from datetime import date, datetime

from asis.path15.got_a import get_delivery_date
from asis.path15.got_b import delivery_date

friday_dt, friday = datetime(2026, 8, 21, 23, 40), date(2026, 8, 21)

print("A returns ", get_delivery_date(friday_dt))
print("B returns ", delivery_date(friday, 3))
print("A negative", get_delivery_date(friday_dt, -1).date())
try:
    delivery_date(friday, -1)
except ValueError as e:
    print("B negative", type(e).__name__, e)
print("A no args ", type(get_delivery_date()).__name__, "today walks in")
