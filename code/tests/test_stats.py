import pytest

from reviewshop.stats import status_counts

ORDERS = [{"status": "pending"}, {"status": "shipping"},
          {"status": "pending"}, {"status": "cancelled"}]


def test_상태별로_센다():
    got = status_counts(ORDERS)
    assert got == {"pending": 2, "shipping": 1, "delivered": 0, "cancelled": 1}


def test_취소를_빼고_셀_수_있다():
    got = status_counts(ORDERS, include_cancelled=False)
    assert got["cancelled"] == 0


def test_모르는_상태는_거부한다():
    with pytest.raises(ValueError):
        status_counts([{"status": "ready"}])


def test_상태가_없으면_터진다():
    with pytest.raises(KeyError):
        status_counts([{}])
