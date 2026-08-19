"""통과시킨 산출물도 못 박아 둔다. 이 코드는 고치지 않고 그대로 쓴다."""
import pytest

from asis.path5.got import Line, cart_total


def test_빈_장바구니는_0원():
    assert cart_total([]) == 0


def test_합계를_정수로_돌려준다():
    assert cart_total([Line(1_200, 2), Line(800, 1)]) == 3_200


def test_수량이_0이면_거부한다():
    with pytest.raises(ValueError):
        cart_total([Line(1_200, 0)])
