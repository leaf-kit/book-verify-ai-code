"""쪽 나누기와 글자 자르기. 끝값을 코드에 적어 둔다."""

ELLIPSIS = "..."


def page_of(items: list, page: int, size: int) -> list:
    """1쪽부터 센다. 없는 쪽을 물으면 거부한다."""
    if page < 1:
        raise ValueError("쪽 번호는 1부터다")
    if size < 1:
        raise ValueError("쪽 크기는 1 이상이다")
    start = (page - 1) * size
    if start >= len(items) and items:
        raise IndexError(f"없는 쪽이다: {page}쪽")
    return items[start:start + size]


def cut(text: str, limit: int) -> str:
    """말줄임표까지 합해서 limit 글자를 넘지 않는다."""
    if limit < len(ELLIPSIS):
        raise ValueError(f"limit 은 {len(ELLIPSIS)} 이상이어야 한다")
    if len(text) <= limit:
        return text
    return text[:limit - len(ELLIPSIS)] + ELLIPSIS
