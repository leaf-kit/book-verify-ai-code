from asis.path10.mixed import calculate_order_total

items = [{"price": 20_000, "qty": 1}]
big = [{"price": 60_000, "qty": 1}]
print("쿠폰 없음        ", calculate_order_total(items))
print("쿠폰 3만원       ", calculate_order_total(items, {"amount": 30_000}))
print("6만원 주문       ", calculate_order_total(big))
print("6만원 + 쿠폰 6만 ", calculate_order_total(big, {"amount": 60_000}))
