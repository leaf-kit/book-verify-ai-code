"""세 가지 다 리뷰를 통과한 코드다. 셋 다 문제가 있다."""

from typing import Optional


def find_price(catalog: dict[str, int], sku: str) -> int:
    """상품 가격을 돌려준다."""
    return catalog.get(sku)


def charge(amount: int, card: Optional[str]) -> None:
    """결제한다. 실패하면 알기 쉬운 메시지를 남긴다."""
    try:
        if not card:
            raise ValueError("카드 정보가 없습니다")
        if amount <= 0:
            raise ValueError("결제 금액이 올바르지 않습니다")
    except ValueError as e:
        raise ValueError(f"결제에 실패했습니다: {e}")


def test_find_price():
    """가격 조회 테스트."""
    result = find_price({"A": 1000}, "A")
    assert result is not None
