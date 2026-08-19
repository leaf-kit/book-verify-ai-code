"""Calls both functions on the same values and prints them side by side."""

from asis.path1.got import calculate_points
from asis.path1.human import calc_pt

print(f"{'amount':>9} {'received':>10} {'human':>10}")
for amount in (9_999, 50_000, 100_000, 149_999):
    print(f"{amount:>9,} {calculate_points(amount):>10,} {calc_pt(amount):>10,}")
