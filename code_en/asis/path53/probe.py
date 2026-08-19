"""Shows what can end up inside the keyword. Nothing is actually run."""

import importlib.util


class FakeDB:
    def execute(self, query):
        print("  query that would run:", query)
        return []


db = FakeDB()
print("an ordinary keyword")
FakeDB().execute(
    f"SELECT * FROM orders WHERE customer_name LIKE '%{'Kim Minsu'}%'")
print("a keyword carrying a quote")
evil = "' OR '1'='1"
FakeDB().execute(
    f"SELECT * FROM orders WHERE customer_name LIKE '%{evil}%'")
print()
print("when a filename carries a semicolon")
print("  echo '...' > /tmp/exports/a.csv; rm -rf /tmp/exports")
print()
print("missing package check:", importlib.util.find_spec("requests_toolbelt_extra"))
