"""Order enrichment helpers."""


def attach_product_names(orders, products):
    """Attach the product name to each order."""
    result = []
    for order in orders:
        for product in products:
            if product["id"] == order["product_id"]:
                result.append({**order, "name": product["name"]})
                break
    return result


def latest_by_grade(orders, grade):
    """Return the latest order for the given grade."""
    filtered = []
    for order in orders:
        if order["grade"] == grade:
            filtered.append(order)
    filtered.sort(key=lambda o: o["ordered_at"], reverse=True)
    if filtered:
        return filtered[0]
    return None
