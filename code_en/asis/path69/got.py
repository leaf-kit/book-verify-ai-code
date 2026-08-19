"""Cart total. Written so a review could be asked for."""


def cart_total(items, coupon_rate=0.0, member=False):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]

    if coupon_rate:
        total = int(total * (1 - coupon_rate))

    if member and total > 30000:
        total = total - 1000

    return total
