"""주문 검색. 밖에서 온 값은 값으로만 다룬다."""

import csv
import os
from pathlib import Path
from typing import Any

EXPORT_DIR = Path("/tmp/exports")
MAX_KEYWORD = 50


def search_orders(db: Any, keyword: str) -> list:
    """고객 이름으로 주문을 찾는다. 검색어는 값으로만 넘긴다."""
    if not keyword or len(keyword) > MAX_KEYWORD:
        raise ValueError(f"검색어는 1자 이상 {MAX_KEYWORD}자 이하여야 한다")
    query = "SELECT * FROM orders WHERE customer_name LIKE ?"
    return db.execute(query, (f"%{keyword}%",))


def export_csv(rows: list[dict], filename: str) -> Path:
    """CSV 로 내보낸다. 파일 이름은 우리가 정한 자리에만 만든다."""
    safe = Path(filename).name
    if not safe.endswith(".csv"):
        raise ValueError("csv 파일만 내보낸다")
    path = EXPORT_DIR / safe
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else [])
        writer.writeheader()
        writer.writerows(rows)
    return path


def api_key() -> str:
    """열쇠는 코드가 아니라 환경에서 읽는다."""
    key = os.environ.get("SHOP_API_KEY")
    if not key:
        raise RuntimeError("SHOP_API_KEY 가 없다")
    return key
