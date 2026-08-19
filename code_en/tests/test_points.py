import pytest

from reviewshop.points import points_for


def test_under_one_unit_earns_nothing():
    assert points_for(0) == 0
    assert points_for(9_999) == 0


def test_the_multiplier_changes_at_the_edge():
    assert points_for(49_999) == 400        # 40,000 band, no multiplier
    assert points_for(50_000) == 750        # 1.5x starts at exactly 50,000
    assert points_for(99_999) == 1_350      # 1.5x of the 900 earned at 90,000
    assert points_for(100_000) == 2_000     # 2x starts at exactly 100,000


def test_no_half_won_is_ever_produced():
    assert isinstance(points_for(70_000), int)
    assert points_for(70_000) == 1_050


def test_a_negative_amount_is_refused():
    with pytest.raises(ValueError):
        points_for(-1)
