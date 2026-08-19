"""Presses on the spots a person left out."""

from asis.path8.human import apply_discount, split_name

print("rate 1.5", apply_discount(10_000, 1.5))
print("rate -1 ", apply_discount(10_000, -1))
try:
    split_name("Madonna")
except Exception as e:
    print("one-word name", type(e).__name__, e)
