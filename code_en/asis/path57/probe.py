"""Feeds values into the code built from the vague spec."""

from datetime import date

from asis.path57.got import calculate_refund

TODAY = date(2026, 8, 19)


def order(days_ago, **kw):
    base = {"ordered_at": date.fromordinal(TODAY.toordinal() - days_ago),
            "amount": 50_000}
    base.update(kw)
    return base


print("7 days ago, basic  ", calculate_refund(order(7), TODAY))
vip = calculate_refund(order(7, grade="gold"), TODAY)
print("7 days ago, gold   ", vip, "the perk was decided to be 10 percent")
print("40 days ago, gold  ", calculate_refund(order(40, grade="gold"), TODAY))
gone = calculate_refund(order(40, shipped=True), TODAY)
print("40 days ago, shipped", gone, "zero owed, and shipping was still deducted")
part = calculate_refund(order(10, shipped=True), TODAY)
print("10 days ago, shipped", part, "handle it appropriately meant deduct 3,000")
