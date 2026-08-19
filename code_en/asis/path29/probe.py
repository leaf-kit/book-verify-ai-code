"""Walks the branches one at a time."""

from asis.path29.got import order_status, shippable

cases = [
    ("unpaid, unshipped, not cancelled", False, False, False),
    ("paid, unshipped, not cancelled", True, False, False),
    ("paid, shipped, not cancelled", True, True, False),
    ("unpaid, shipped, not cancelled", False, True, False),
    ("paid, shipped, cancelled", True, True, True),
]
for label, paid, shipped, cancelled in cases:
    print(f"{label:34s} {order_status(paid, shipped, cancelled)}")

print()
print("empty list      ", shippable([]))
print("no warehouse set", len(shippable([{"paid": True}])), "orders")
