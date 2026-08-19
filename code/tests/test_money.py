import pytest

from reviewshop.money import Money


def test_더하기와_빼기():
    assert (Money(1200) + Money(800)).won == 2000
    assert (Money(1200) - Money(800)).won == 400


def test_소수는_거부한다():
    with pytest.raises(TypeError):
        Money(1200.5)
