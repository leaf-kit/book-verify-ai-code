"""받은 지적 다섯 개를 하나씩 확인한다."""

from asis.path69.got import cart_total

items = [{"price": 10_000, "qty": 2}]

print("지적 2 확인. 쿠폰율 1.5")
print("  결과", cart_total(items, coupon_rate=1.5), "음수가 맞습니다")

print("지적 3 확인. price 키가 없는 항목")
try:
    cart_total([{"qty": 1}])
except KeyError as e:
    print("  KeyError", e, "터지는 게 맞습니다. 다만 조용히 넘기면 안 됩니다")

print()
print("지적 1 확인. coupon_rate 0 일 때 타입")
print("  ", type(cart_total(items)).__name__, "int 입니다. 지적이 틀렸습니다")

print("놓친 것 확인. 회원이고 정확히 30,000원")
print("  ", cart_total([{"price": 30_000, "qty": 1}], member=True), "할인이 안 붙었습니다")
