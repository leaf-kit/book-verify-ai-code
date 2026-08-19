"""Shows how the two differ once an unknown grade walks in."""

from asis.path21.got_a import shipping_fee as fee_a
from asis.path21.got_b import shipping_fee as fee_b

print("A unknown grade", fee_a("VIP"), "won. the basic fee goes out quietly")
try:
    fee_b("VIP")
except ValueError as e:
    print("B unknown grade", type(e).__name__, e)
print("A adding a grade  put another elif block inside the function")
print("B adding a grade  put another row in the table")
