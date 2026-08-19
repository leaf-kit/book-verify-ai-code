"""환불 금액. 1장에서 처음 보고, 뒤에서 계속 다시 본다."""

from datetime import date

from reviewshop.money import Money

FULL_DAYS = 7
HALF_DAYS = 30


def refund_amount(paid: Money, bought_on: date, today: date,
                  is_member: bool, shipping: Money) -> Money:
    """환불액을 원 단위로 돌려준다. 못 돌려주면 0원이다."""
    if today < bought_on:
        raise ValueError("산 날보다 이른 날짜로는 계산하지 않는다")

    days = (today - bought_on).days
    if days <= FULL_DAYS:
        refund = paid
    elif days <= HALF_DAYS:
        refund = Money(paid.won // 2)
    else:
        refund = Money(0)

    if is_member and refund.won > 0:
        refund = refund + shipping
    return refund
