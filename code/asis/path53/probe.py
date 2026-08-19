"""검색어에 무엇이 들어갈 수 있는지 본다. 실제로 실행하지는 않는다."""

import importlib.util


class FakeDB:
    def execute(self, query):
        print("  실행될 질의:", query)
        return []


db = FakeDB()
print("보통 검색어")
FakeDB().execute(
    f"SELECT * FROM orders WHERE customer_name LIKE '%{'김민수'}%'")
print("따옴표가 든 검색어")
evil = "' OR '1'='1"
FakeDB().execute(
    f"SELECT * FROM orders WHERE customer_name LIKE '%{evil}%'")
print()
print("파일 이름에 세미콜론이 들어오면")
print("  echo '...' > /tmp/exports/a.csv; rm -rf /tmp/exports")
print()
print("없는 패키지 확인:", importlib.util.find_spec("requests_toolbelt_extra"))
