"""갈래를 하나씩 밟아 본다."""

from asis.path29.got import order_status, shippable

cases = [
    ("결제 안 함, 배송 안 함, 취소 안 함", False, False, False),
    ("결제함, 배송 안 함, 취소 안 함", True, False, False),
    ("결제함, 배송함, 취소 안 함", True, True, False),
    ("결제 안 함, 배송함, 취소 안 함", False, True, False),
    ("결제함, 배송함, 취소함", True, True, True),
]
for label, paid, shipped, cancelled in cases:
    print(f"{label:28s} {order_status(paid, shipped, cancelled)}")

print()
print("빈 목록      ", shippable([]))
print("창고 지정 없음", len(shippable([{"paid": True}])), "건")
