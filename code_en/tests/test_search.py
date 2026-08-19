import pytest

from reviewshop.search import export_csv, search_orders


class FakeDB:
    def __init__(self):
        self.calls = []

    def execute(self, query, params=None):
        self.calls.append((query, params))
        return []


def test_the_keyword_is_passed_as_a_value():
    db = FakeDB()
    search_orders(db, "Kim Minsu")
    query, params = db.calls[0]
    assert "?" in query
    assert params == ("%Kim Minsu%",)


def test_an_empty_or_overlong_keyword_is_refused():
    db = FakeDB()
    with pytest.raises(ValueError):
        search_orders(db, "")
    with pytest.raises(ValueError):
        search_orders(db, "a" * 51)


def test_the_path_is_stripped_from_the_filename(tmp_path, monkeypatch):
    import reviewshop.search as mod
    monkeypatch.setattr(mod, "EXPORT_DIR", tmp_path)
    path = export_csv([{"id": 1}], "../../etc/passwd.csv")
    assert path.parent == tmp_path
    assert path.name == "passwd.csv"


def test_anything_that_is_not_csv_is_refused(tmp_path, monkeypatch):
    import reviewshop.search as mod
    monkeypatch.setattr(mod, "EXPORT_DIR", tmp_path)
    with pytest.raises(ValueError):
        export_csv([{"id": 1}], "a.sh")
