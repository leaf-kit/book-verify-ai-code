"""Feeds the same input to both versions."""

from asis.path11.got import chunk_list, extract_numbers, format_duration, get_extension
from asis.path11.human import chunks, ext, mmss, nums

print("negative string A ", extract_numbers("balance -500 won"))
print("negative string B ", nums("balance -500 won"))
print("name with no dot A", repr(get_extension("README")))
print("name with no dot B", repr(ext("README")))
print("zero seconds A    ", format_duration(0))
print("zero seconds B    ", mmss(0))
try:
    chunk_list([1, 2, 3], 0)
except Exception as e:
    print("size 0, A         ", type(e).__name__)
try:
    chunks([1, 2, 3], 0)
except Exception as e:
    print("size 0, B         ", type(e).__name__, e)
