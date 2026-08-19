"""장바구니 합계. 리뷰를 시켜 보려고 만든 코드다."""


def cart_total(items, coupon_rate=0.0, member=False):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]

    if coupon_rate:
        total = int(total * (1 - coupon_rate))

    if member and total > 30000:
        total = total - 1000

    return total
