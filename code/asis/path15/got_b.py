"""영업일 기준 배송 예정일."""

from datetime import date, timedelta

WEEKEND = (5, 6)


def delivery_date(ordered_on: date, business_days: int) -> date:
    """주문일 다음 날부터 세어 영업일 N일 뒤를 돌려준다.

    공휴일은 모른다. 부르는 쪽에서 처리한다.
    """
    if business_days < 0:
        raise ValueError("영업일은 음수가 될 수 없다")

    day, counted = ordered_on, 0
    while counted < business_days:
        day += timedelta(days=1)
        if day.weekday() not in WEEKEND:
            counted += 1
    return day
