"""끝값을 하나씩 넣어 본다."""

from asis.path35.got import paginate, truncate

items = list(range(1, 8))          # 1에서 7까지 일곱 개

print("1쪽, 3개씩   ", paginate(items, 1, 3))
print("3쪽, 3개씩   ", paginate(items, 3, 3))
print("4쪽, 3개씩   ", paginate(items, 4, 3), "빈 목록. 없는 쪽인데 조용합니다")
print("0쪽, 3개씩   ", paginate(items, 0, 3), "뒤에서 세어 버립니다")
print("-1쪽, 3개씩  ", paginate(items, -1, 3))
print()
print("길이 5, 딱 5자 ", repr(truncate("abcde", 5)))
print("길이 5, 6자    ", repr(truncate("abcdef", 5)), "8자가 됐습니다")
