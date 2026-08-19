"""테스트를 먼저 받았다. 받은 그대로 두고 구현이 여기에 맞췄다."""
import pytest

from asis.path22.got import final_amount


def test_쿠폰이_없으면_소계에_배송비():
    assert final_amount(20_000) == 23_000


def test_쿠폰을_뺀_금액으로_배송비를_판정한다():
    assert final_amount(35_000, 10_000) == 28_000


def test_기준값_자신은_무료다():
    assert final_amount(30_000) == 30_000


def test_쿠폰이_소계보다_크면_소계까지만():
    assert final_amount(10_000, 50_000) == 3_000


def test_음수는_거부한다():
    with pytest.raises(ValueError):
        final_amount(-1)
