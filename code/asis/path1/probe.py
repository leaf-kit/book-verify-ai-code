"""두 함수를 같은 값으로 불러 나란히 본다."""

from asis.path1.got import calculate_points
from asis.path1.human import calc_pt

print(f"{'구매액':>9} {'받은 코드':>10} {'사람 코드':>10}")
for amount in (9_999, 50_000, 100_000, 149_999):
    print(f"{amount:>9,} {calculate_points(amount):>10,} {calc_pt(amount):>10,}")
