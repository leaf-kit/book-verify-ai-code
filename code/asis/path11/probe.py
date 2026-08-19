"""같은 입력을 두 벌에 넣어 본다."""

from asis.path11.got import chunk_list, extract_numbers, format_duration, get_extension
from asis.path11.human import chunks, ext, mmss, nums

print("음수 문자열 A ", extract_numbers("잔액 -500원"))
print("음수 문자열 B ", nums("잔액 -500원"))
print("점 없는 이름 A", repr(get_extension("README")))
print("점 없는 이름 B", repr(ext("README")))
print("0초 A         ", format_duration(0))
print("0초 B         ", mmss(0))
try:
    chunk_list([1, 2, 3], 0)
except Exception as e:
    print("size 0, A     ", type(e).__name__)
try:
    chunks([1, 2, 3], 0)
except Exception as e:
    print("size 0, B     ", type(e).__name__, e)
