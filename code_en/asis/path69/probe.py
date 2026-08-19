"""Checks the five findings one at a time."""

from asis.path69.got import cart_total

items = [{"price": 10_000, "qty": 2}]

print("finding 2, coupon rate 1.5")
print("  result", cart_total(items, coupon_rate=1.5), "negative, so this one holds")

print("finding 3, an item with no price key")
try:
    cart_total([{"qty": 1}])
except KeyError as e:
    print("  KeyError", e, "blowing up is right. it just must not pass quietly")

print()
print("finding 1, the type when coupon_rate is 0")
print("  ", type(cart_total(items)).__name__, "it is int. the finding was wrong")

print("what it missed, a member at exactly 30,000")
print("  ", cart_total([{"price": 30_000, "qty": 1}], member=True), "no discount")
