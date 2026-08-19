import pytest

from reviewshop.paging import cut, page_of

ITEMS = list(range(1, 8))


def test_첫_쪽과_마지막_쪽():
    assert page_of(ITEMS, 1, 3) == [1, 2, 3]
    assert page_of(ITEMS, 3, 3) == [7]


def test_없는_쪽과_0쪽과_음수쪽을_거부한다():
    with pytest.raises(IndexError):
        page_of(ITEMS, 4, 3)
    with pytest.raises(ValueError):
        page_of(ITEMS, 0, 3)
    with pytest.raises(ValueError):
        page_of(ITEMS, -1, 3)


def test_빈_목록은_빈_쪽을_준다():
    assert page_of([], 1, 3) == []


def test_자른_글자가_한도를_안_넘는다():
    assert cut("abcde", 5) == "abcde"
    assert cut("abcdef", 5) == "ab..."
    assert len(cut("abcdefghij", 5)) == 5
