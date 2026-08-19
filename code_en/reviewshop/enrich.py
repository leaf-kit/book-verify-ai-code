"""Attaching product names to orders. The lookup is left to a dict."""


def attach_product_names(orders: list[dict], products: list[dict]) -> list[dict]:
    """Attaches a name to each order. An unknown product is refused."""
    name_by_id = {p["id"]: p["name"] for p in products}
    out = []
    for order in orders:
        pid = order["product_id"]
        if pid not in name_by_id:
            raise KeyError(f"no such product: {pid}")
        out.append({**order, "name": name_by_id[pid]})
    return out


def latest_by_grade(orders: list[dict], grade: str) -> dict | None:
    """The most recent order in that grade. None if there is none."""
    same = [o for o in orders if o["grade"] == grade]
    return max(same, key=lambda o: o["ordered_at"], default=None)
