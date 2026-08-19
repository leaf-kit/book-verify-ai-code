"""Utility helpers."""

from typing import List, Optional


def extract_numbers(text: str) -> List[int]:
    """Extract all numbers from the given text.

    Args:
        text: The input string.

    Returns:
        A list of integers found in the text.
    """
    result = []
    current = ""
    for char in text:
        if char.isdigit():
            current += char
        elif current:
            result.append(int(current))
            current = ""
    if current:
        result.append(int(current))
    return result


def chunk_list(items: List, size: int = 10) -> List[List]:
    """Split a list into chunks of the given size."""
    return [items[i:i + size] for i in range(0, len(items), size)]


def get_extension(filename: str) -> Optional[str]:
    """Get the file extension from a filename."""
    try:
        return filename.split(".")[-1].lower()
    except Exception:
        return None


def format_duration(seconds: int) -> str:
    """Format a duration in seconds as a human readable string."""
    minutes = seconds // 60
    remaining = seconds % 60
    return f"{minutes}분 {remaining}초"
