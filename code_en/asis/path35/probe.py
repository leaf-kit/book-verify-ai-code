"""Feeds the end values in one at a time."""

from asis.path35.got import paginate, truncate

items = list(range(1, 8))          # seven items, 1 through 7

print("page 1, size 3 ", paginate(items, 1, 3))
print("page 3, size 3 ", paginate(items, 3, 3))
print("page 4, size 3 ", paginate(items, 4, 3), "empty. no such page, and no complaint")
print("page 0, size 3 ", paginate(items, 0, 3), "it counts from the back")
print("page -1, size 3", paginate(items, -1, 3))
print()
print("limit 5, exactly 5 chars", repr(truncate("abcde", 5)))
print("limit 5, 6 chars        ", repr(truncate("abcdef", 5)), "came out 8 chars")
