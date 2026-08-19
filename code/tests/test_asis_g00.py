"""받은 그대로의 함수가 지금도 그렇게 도는지 못 박아 둔다.

이 테스트가 깨지면 책의 본문이 틀린 것이다. 고치는 것은 got.py 가 아니라 본문이다.
"""
from datetime import datetime, timedelta

from asis.path0.got import calculate_refund

NOW = datetime.now()


def test_서른날_지난_회원이_배송비를_받는다():
    got = calculate_refund(50000, NOW - timedelta(days=60), True)
    assert got == 3000.0


def test_미래에_산_주문이_전액_환불된다():
    got = calculate_refund(50000, NOW + timedelta(days=3), False)
    assert got == 50000.0


def test_절반이_반원이_된다():
    got = calculate_refund(33333, NOW - timedelta(days=20), False)
    assert got == 16666.5


def test_날짜가_문자열이면_조용히_0원():
    got = calculate_refund(50000, "2026-03-01", False)
    assert got == 0.0
