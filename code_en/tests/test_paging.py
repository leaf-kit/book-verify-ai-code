import pytest

from reviewshop.paging import cut, page_of

ITEMS = list(range(1, 8))


def test_first_page_and_last_page():
    assert page_of(ITEMS, 1, 3) == [1, 2, 3]
    assert page_of(ITEMS, 3, 3) == [7]


def test_missing_page_and_zero_and_negative_are_refused():
    with pytest.raises(IndexError):
        page_of(ITEMS, 4, 3)
    with pytest.raises(ValueError):
        page_of(ITEMS, 0, 3)
    with pytest.raises(ValueError):
        page_of(ITEMS, -1, 3)


def test_an_empty_list_gives_an_empty_page():
    assert page_of([], 1, 3) == []


def test_the_cut_text_never_exceeds_the_limit():
    assert cut("abcde", 5) == "abcde"
    assert cut("abcdef", 5) == "ab..."
    assert len(cut("abcdefghij", 5)) == 5
