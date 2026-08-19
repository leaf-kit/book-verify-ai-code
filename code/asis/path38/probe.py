"""없음과 0이 같은 취급을 받는지 본다."""

from asis.path38.got import final_price, order_label

print("설정 없음         ", final_price(10_000, {}))
print("할인율 0으로 설정 ", final_price(10_000, {"discount_rate": 0}), "할인 없음인데 10퍼센트가 먹었습니다")
print("할인율 0.15       ", final_price(9_990, {"discount_rate": 0.15}), "원 단위가 아닙니다")
print()
print("주문 0건          ", repr(order_label(0)))
print("아직 안 세어 봄   ", repr(order_label(None)), "모른다는 뜻인데 없다고 답합니다")
print("주문 3건          ", repr(order_label(3)))
