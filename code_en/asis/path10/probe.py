from asis.path10.mixed import calculate_order_total

items = [{"price": 20_000, "qty": 1}]
big = [{"price": 60_000, "qty": 1}]
print("no coupon          ", calculate_order_total(items))
print("30,000 coupon      ", calculate_order_total(items, {"amount": 30_000}))
print("60,000 order       ", calculate_order_total(big))
print("60,000 plus coupon ", calculate_order_total(big, {"amount": 60_000}))
