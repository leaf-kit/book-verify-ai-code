"""모호한 스펙으로 받은 코드에 값을 넣어 본다."""

from datetime import date

from asis.path57.got import calculate_refund

TODAY = date(2026, 8, 19)


def order(days_ago, **kw):
    base = {"ordered_at": date.fromordinal(TODAY.toordinal() - days_ago),
            "amount": 50_000}
    base.update(kw)
    return base


print("7일 전, 일반    ", calculate_refund(order(7), TODAY))
vip = calculate_refund(order(7, grade="우수"), TODAY)
print("7일 전, 우수    ", vip, "우대가 10퍼센트로 정해졌습니다")
print("40일 전, 우수   ", calculate_refund(order(40, grade="우수"), TODAY))
gone = calculate_refund(order(40, shipped=True), TODAY)
print("40일 전, 배송함 ", gone, "0원인데 배송비를 뺐습니다")
part = calculate_refund(order(10, shipped=True), TODAY)
print("10일 전, 배송함 ", part, "적절히 처리가 3천원 차감이었습니다")
