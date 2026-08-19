"""Pagination helpers."""


def paginate(items, page=1, size=20):
    """Return the items for the given page."""
    start = (page - 1) * size
    end = start + size
    return items[start:end]


def truncate(text, length=30):
    """Truncate text to the given length."""
    if len(text) > length:
        return text[:length] + "..."
    return text
