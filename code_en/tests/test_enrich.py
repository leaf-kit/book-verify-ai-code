import pytest

from reviewshop.enrich import attach_product_names, latest_by_grade

PRODUCTS = [{"id": 1, "name": "tshirt"}, {"id": 2, "name": "socks"}]


def test_names_get_attached():
    got = attach_product_names([{"product_id": 2}], PRODUCTS)
    assert got[0]["name"] == "socks"


def test_an_unknown_product_is_refused():
    with pytest.raises(KeyError):
        attach_product_names([{"product_id": 99}], PRODUCTS)


def test_no_orders_means_no_result():
    assert attach_product_names([], PRODUCTS) == []


def test_latest_order_per_grade():
    orders = [
        {"grade": "gold", "ordered_at": "2026-08-01"},
        {"grade": "gold", "ordered_at": "2026-08-19"},
        {"grade": "basic", "ordered_at": "2026-08-20"},
    ]
    assert latest_by_grade(orders, "gold")["ordered_at"] == "2026-08-19"
    assert latest_by_grade(orders, "platinum") is None
