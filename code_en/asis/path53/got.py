"""Admin order search."""

import os
from typing import Any

API_KEY = "sk-live-3f9a2b7c1d8e4f5a"
EXPORT_DIR = "/tmp/exports"


def search_orders(db: Any, keyword: str) -> list:
    """Search orders by customer name."""
    query = f"SELECT * FROM orders WHERE customer_name LIKE '%{keyword}%'"
    return db.execute(query)


def export_csv(rows: list, filename: str) -> str:
    """Export rows to a CSV file."""
    path = os.path.join(EXPORT_DIR, filename)
    os.system(f"echo '{rows}' > {path}")
    return path
