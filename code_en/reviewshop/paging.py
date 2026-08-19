"""Paging and truncation. The end values are written into the code."""

ELLIPSIS = "..."


def page_of(items: list, page: int, size: int) -> list:
    """Pages count from 1. Asking for a page that does not exist is refused."""
    if page < 1:
        raise ValueError("page numbers start at 1")
    if size < 1:
        raise ValueError("page size must be at least 1")
    start = (page - 1) * size
    if start >= len(items) and items:
        raise IndexError(f"no such page: page {page}")
    return items[start:start + size]


def cut(text: str, limit: int) -> str:
    """The ellipsis counts toward the limit, so the result never exceeds it."""
    if limit < len(ELLIPSIS):
        raise ValueError(f"limit must be at least {len(ELLIPSIS)}")
    if len(text) <= limit:
        return text
    return text[:limit - len(ELLIPSIS)] + ELLIPSIS
