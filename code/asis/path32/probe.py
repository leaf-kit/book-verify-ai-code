"""결제 중간에 실패했을 때 무엇이 남는지 본다."""

from asis.path32.got import process_checkout

stock = {"티셔츠": 5}
orders = {}

got = process_checkout(stock, orders, "A1", "티셔츠", 2, card=None)

print("반환값        ", got)
print("남은 재고     ", stock, "  2장이 이미 빠졌습니다")
print("저장된 주문   ", orders, "  결제 안 된 주문이 남았습니다")
print()
print("재고 부족일 때 ", process_checkout(stock, orders, "A2", "티셔츠", 99, card="x"))
print("카드 없을 때   ", None, "  둘이 같은 값입니다")
