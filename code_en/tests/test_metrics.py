"""Pins the two numbers quoted in 22.3."""

from metrics.roundtrips import load, revert_ratio, roundtrips


def test_average_roundtrips():
    assert roundtrips(load()) == 2.0


def test_revert_ratio_of_merged_only():
    assert round(revert_ratio(load()), 2) == 0.29


def test_unmerged_change_is_not_counted():
    reviews = [r for r in load() if not r["merged"]]
    assert len(reviews) == 1
