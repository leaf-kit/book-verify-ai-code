"""Measures this book's example repository. What you do on first contact."""

from pathlib import Path

root = Path(__file__).resolve().parents[2]
shop = root / "reviewshop"
tests = root / "tests"


def lines(path):
    return sum(len(f.read_text(encoding="utf-8").splitlines())
               for f in sorted(path.glob("*.py")))


print("modules      ", len(list(shop.glob("*.py"))) - 1)
print("source lines ", lines(shop))
print("test files   ", len(list(tests.glob("test_*.py"))))
print("test lines   ", lines(tests))
print()
print("the five largest modules")
sizes = [(len(f.read_text(encoding="utf-8").splitlines()), f.name)
         for f in shop.glob("*.py") if f.name != "__init__.py"]
for n, name in sorted(sizes, reverse=True)[:5]:
    print(f"  {name:20s} {n:3d} lines")
