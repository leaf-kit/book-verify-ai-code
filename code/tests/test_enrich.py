import pytest

from reviewshop.enrich import attach_product_names, latest_by_grade

PRODUCTS = [{"id": 1, "name": "티셔츠"}, {"id": 2, "name": "양말"}]


def test_이름을_붙인다():
    got = attach_product_names([{"product_id": 2}], PRODUCTS)
    assert got[0]["name"] == "양말"


def test_없는_상품은_거부한다():
    with pytest.raises(KeyError):
        attach_product_names([{"product_id": 99}], PRODUCTS)


def test_빈_주문은_빈_결과():
    assert attach_product_names([], PRODUCTS) == []


def test_등급별_최근_주문():
    orders = [
        {"grade": "우수", "ordered_at": "2026-08-01"},
        {"grade": "우수", "ordered_at": "2026-08-19"},
        {"grade": "일반", "ordered_at": "2026-08-20"},
    ]
    assert latest_by_grade(orders, "우수")["ordered_at"] == "2026-08-19"
    assert latest_by_grade(orders, "최우수") is None
