"""Order search. Values from outside stay values."""

import csv
import os
from pathlib import Path
from typing import Any

EXPORT_DIR = Path("/tmp/exports")
MAX_KEYWORD = 50


def search_orders(db: Any, keyword: str) -> list:
    """Finds orders by customer name. The keyword is passed as a value."""
    if not keyword or len(keyword) > MAX_KEYWORD:
        raise ValueError(f"the keyword must be 1 to {MAX_KEYWORD} characters")
    query = "SELECT * FROM orders WHERE customer_name LIKE ?"
    return db.execute(query, (f"%{keyword}%",))


def export_csv(rows: list[dict], filename: str) -> Path:
    """Exports to CSV. The file only ever lands in a directory we chose."""
    safe = Path(filename).name
    if not safe.endswith(".csv"):
        raise ValueError("only csv files are exported")
    path = EXPORT_DIR / safe
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else [])
        writer.writeheader()
        writer.writerows(rows)
    return path


def api_key() -> str:
    """The key is read from the environment, never from the code."""
    key = os.environ.get("SHOP_API_KEY")
    if not key:
        raise RuntimeError("SHOP_API_KEY is not set")
    return key
