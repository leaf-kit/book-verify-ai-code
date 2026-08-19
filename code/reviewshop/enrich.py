"""주문에 상품 이름 붙이기. 찾는 일은 dict 에 맡긴다."""


def attach_product_names(orders: list[dict], products: list[dict]) -> list[dict]:
    """주문마다 상품 이름을 붙인다. 없는 상품이면 거부한다."""
    name_by_id = {p["id"]: p["name"] for p in products}
    out = []
    for order in orders:
        pid = order["product_id"]
        if pid not in name_by_id:
            raise KeyError(f"없는 상품이다: {pid}")
        out.append({**order, "name": name_by_id[pid]})
    return out


def latest_by_grade(orders: list[dict], grade: str) -> dict | None:
    """그 등급의 가장 최근 주문. 없으면 None."""
    same = [o for o in orders if o["grade"] == grade]
    return max(same, key=lambda o: o["ordered_at"], default=None)
