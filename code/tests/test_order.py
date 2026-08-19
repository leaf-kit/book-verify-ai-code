import pytest

from reviewshop.order import order_status


def test_여덟_조합_중_일곱을_밟는다():
    assert order_status(False, False, False) == "결제대기"
    assert order_status(True, False, False) == "결제완료"
    assert order_status(True, True, False) == "배송중"
    assert order_status(True, False, True) == "취소됨"
    assert order_status(True, True, True) == "취소됨"
    assert order_status(False, False, True) == "취소됨"


def test_결제_없이_배송된_조합은_거부한다():
    with pytest.raises(ValueError):
        order_status(False, True, False)
    with pytest.raises(ValueError):
        order_status(False, True, True)
