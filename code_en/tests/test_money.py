import pytest

from reviewshop.money import Money


def test_add_and_subtract():
    assert (Money(1200) + Money(800)).won == 2000
    assert (Money(1200) - Money(800)).won == 400


def test_a_fraction_is_refused():
    with pytest.raises(TypeError):
        Money(1200.5)
