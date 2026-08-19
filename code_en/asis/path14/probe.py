"""Even a good output has nothing about what I never said. Let us measure."""

from datetime import date

from asis.path15.got_b import delivery_date

friday = date(2026, 8, 21)

print("3 business days  ", delivery_date(friday, 3))
print("1000 business days", delivery_date(friday, 1000))
print("loop iterations  ", 1000 * 7 // 5, "or so times around")
print("holidays         ", "not handled. the prompt said so explicitly")
print("upper bound check", "none. I never mentioned an upper bound")
