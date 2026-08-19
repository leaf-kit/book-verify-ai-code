"""도는 횟수를 센다. 목록이 커지면 어떻게 되는지 본다."""

import time

from asis.path50.got import attach_product_names

for n in (200, 2_000):
    products = [{"id": i, "name": f"상품{i}"} for i in range(n)]
    orders = [{"product_id": i} for i in range(n)]
    start = time.perf_counter()
    attach_product_names(orders, products)
    ms = (time.perf_counter() - start) * 1000
    print(f"주문 {n:,}건, 상품 {n:,}개  {ms:7.1f}ms   비교 횟수 최대 {n*n:,}회")
