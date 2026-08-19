import pytest

from reviewshop.stats import status_counts

ORDERS = [{"status": "pending"}, {"status": "shipping"},
          {"status": "pending"}, {"status": "cancelled"}]


def test_counting_per_status():
    got = status_counts(ORDERS)
    assert got == {"pending": 2, "shipping": 1, "delivered": 0, "cancelled": 1}


def test_cancelled_can_be_left_out():
    got = status_counts(ORDERS, include_cancelled=False)
    assert got["cancelled"] == 0


def test_an_unknown_status_is_refused():
    with pytest.raises(ValueError):
        status_counts([{"status": "ready"}])


def test_a_missing_status_blows_up():
    with pytest.raises(KeyError):
        status_counts([{}])
