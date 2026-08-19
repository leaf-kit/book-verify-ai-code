"""22.3 이 인용한 지표 두 개를 고정한다."""

from metrics.roundtrips import load, revert_ratio, roundtrips


def test_average_roundtrips():
    assert roundtrips(load()) == 2.0


def test_revert_ratio_of_merged_only():
    assert round(revert_ratio(load()), 2) == 0.29


def test_unmerged_change_is_not_counted():
    reviews = [r for r in load() if not r["merged"]]
    assert len(reviews) == 1
