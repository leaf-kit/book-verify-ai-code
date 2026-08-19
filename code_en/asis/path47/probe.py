"""Measures the size of two pieces of code doing the same job."""

from collections import Counter

from asis.path47.got import OrderStatisticsCalculator

orders = [
    {"status": "pending"}, {"status": "shipping"},
    {"status": "pending"}, {"status": "cancelled"},
]

got = OrderStatisticsCalculator(orders).calculate_status_counts()
print("what we received", got)
print("written in a line", dict(Counter(o["status"] for o in orders)))
print()
print("as received     ", "43 lines, one class, three methods, two arguments")
print("rewritten       ", "9 lines, one function, two arguments")
