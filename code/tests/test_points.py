import pytest

from reviewshop.points import points_for


def test_만원_미만은_없다():
    assert points_for(0) == 0
    assert points_for(9_999) == 0


def test_경계에서_배수가_바뀐다():
    assert points_for(49_999) == 400        # 4만원, 배수 없음
    assert points_for(50_000) == 750        # 딱 5만원부터 1.5배
    assert points_for(99_999) == 1_350      # 9만원 900 의 1.5배
    assert points_for(100_000) == 2_000     # 딱 10만원부터 2배


def test_반원이_생기지_않는다():
    assert isinstance(points_for(70_000), int)
    assert points_for(70_000) == 1_050


def test_음수는_거부한다():
    with pytest.raises(ValueError):
        points_for(-1)
