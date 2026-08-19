"""이 책의 예제 저장소를 재 본다. 처음 보는 저장소에 들어갈 때 하는 일이다."""

from pathlib import Path

root = Path(__file__).resolve().parents[2]
shop = root / "reviewshop"
tests = root / "tests"


def lines(path):
    return sum(len(f.read_text(encoding="utf-8").splitlines())
               for f in sorted(path.glob("*.py")))


print("모듈 수      ", len(list(shop.glob("*.py"))) - 1, "개")
print("본문 줄 수   ", lines(shop), "줄")
print("테스트 파일  ", len(list(tests.glob("test_*.py"))), "개")
print("테스트 줄 수 ", lines(tests), "줄")
print()
print("가장 큰 모듈 다섯")
sizes = [(len(f.read_text(encoding="utf-8").splitlines()), f.name)
         for f in shop.glob("*.py") if f.name != "__init__.py"]
for n, name in sorted(sizes, reverse=True)[:5]:
    print(f"  {name:20s} {n:3d}줄")
