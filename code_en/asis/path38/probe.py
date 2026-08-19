"""Checks whether absence and zero get the same treatment."""

from asis.path38.got import final_price, order_label

print("no setting      ", final_price(10_000, {}))
print("rate 0          ", final_price(10_000, {"discount_rate": 0}), "10 percent hit")
print("rate 0.15       ", final_price(9_990, {"discount_rate": 0.15}), "not whole won")
print()
print("0 orders        ", repr(order_label(0)))
print("not counted yet ", repr(order_label(None)), "unknown, answered none")
print("3 orders        ", repr(order_label(3)))
