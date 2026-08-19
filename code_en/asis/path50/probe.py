"""Counts the passes. Shows what happens as the list grows."""

import time

from asis.path50.got import attach_product_names

for n in (200, 2_000):
    products = [{"id": i, "name": f"product{i}"} for i in range(n)]
    orders = [{"product_id": i} for i in range(n)]
    start = time.perf_counter()
    attach_product_names(orders, products)
    ms = (time.perf_counter() - start) * 1000
    print(f"{n:,} orders, {n:,} products  {ms:7.1f}ms   up to {n*n:,} comparisons")
