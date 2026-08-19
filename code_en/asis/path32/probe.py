"""Shows what is left behind when checkout fails partway through."""

from asis.path32.got import process_checkout

stock = {"tshirt": 5}
orders = {}

got = process_checkout(stock, orders, "A1", "tshirt", 2, card=None)

print("return value  ", got)
print("stock left    ", stock, "  two are already gone")
print("orders stored ", orders, "  an unpaid order is sitting there")
print()
print("out of stock   ", process_checkout(stock, orders, "A2", "tshirt", 99, card="x"))
print("no card        ", None, "  the two are the same value")
