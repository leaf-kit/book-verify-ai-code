"""Puts both functions into the same situation."""

from asis.path6.got import deduct_stock
from asis.path6.human import take

stock = {"apple": 3}
print("unknown item, received", deduct_stock(stock, "banana", 1))
try:
    take(stock, "banana", 1)
except Exception as e:
    print("unknown item, human   ", type(e).__name__)

print("remove 0, received    ", deduct_stock(stock, "apple", 0), stock)
print("remove -5, received   ", deduct_stock(stock, "apple", -5), stock)
