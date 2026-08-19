"""잘 나온 산출물에도 내가 안 말한 것은 없다. 재 보자."""

from datetime import date

from asis.path15.got_b import delivery_date

friday = date(2026, 8, 21)

print("3영업일 뒤   ", delivery_date(friday, 3))
print("1000영업일 뒤", delivery_date(friday, 1000))
print("돌린 횟수    ", 1000 * 7 // 5, "번쯤 루프를 돕니다")
print("공휴일 반영  ", "안 함. 시킬 때 안 한다고 적었습니다")
print("상한 검사    ", "없음. 저는 상한을 말한 적이 없습니다")
