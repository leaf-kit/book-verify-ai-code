"""사람이 빼먹은 자리를 눌러 본다."""

from asis.path8.human import apply_discount, split_name

print("할인율 1.5", apply_discount(10_000, 1.5))
print("할인율 -1 ", apply_discount(10_000, -1))
try:
    split_name("홍길동")
except Exception as e:
    print("이름 한 덩이", type(e).__name__, e)
