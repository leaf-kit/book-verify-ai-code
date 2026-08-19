import pytest

from reviewshop.search import export_csv, search_orders


class FakeDB:
    def __init__(self):
        self.calls = []

    def execute(self, query, params=None):
        self.calls.append((query, params))
        return []


def test_검색어를_값으로_넘긴다():
    db = FakeDB()
    search_orders(db, "김민수")
    query, params = db.calls[0]
    assert "?" in query
    assert params == ("%김민수%",)


def test_너무_길거나_빈_검색어를_거부한다():
    db = FakeDB()
    with pytest.raises(ValueError):
        search_orders(db, "")
    with pytest.raises(ValueError):
        search_orders(db, "가" * 51)


def test_파일_이름의_경로를_떼어_낸다(tmp_path, monkeypatch):
    import reviewshop.search as mod
    monkeypatch.setattr(mod, "EXPORT_DIR", tmp_path)
    path = export_csv([{"id": 1}], "../../etc/passwd.csv")
    assert path.parent == tmp_path
    assert path.name == "passwd.csv"


def test_csv_가_아니면_거부한다(tmp_path, monkeypatch):
    import reviewshop.search as mod
    monkeypatch.setattr(mod, "EXPORT_DIR", tmp_path)
    with pytest.raises(ValueError):
        export_csv([{"id": 1}], "a.sh")
