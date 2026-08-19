"""Puts the two files side by side."""

from asis.path60.cart_page import display_fee, shipping_message
from asis.path60.order_api import shipping_fee

for subtotal in (29_000, 35_000, 50_000):
    api = shipping_fee(subtotal)
    page = display_fee(subtotal)
    mark = "" if api == page else "   <-- page and checkout disagree"
    print(f"{subtotal:,} won   checkout {api:,}   page {page:,}{mark}")

print()
print("what the page says at 35,000:", shipping_message(35_000))
print("what checkout actually does :", shipping_fee(35_000), "won")
