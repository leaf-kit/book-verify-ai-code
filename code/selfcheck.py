"""올리기 전에 내가 먼저 도는 검사. 이 책의 동작 셋을 코드로 옮겼다.

    python3 selfcheck.py reviewshop
    python3 selfcheck.py asis/path41
"""

import ast
import sys
from pathlib import Path

LIMIT = 88


def files(target: Path):
    return [p for p in sorted(target.rglob("*.py")) if p.stem != "__init__"]


def mutable_defaults(target: Path) -> list[str]:
    """리스트나 dict 를 기본값으로 쓰는 함수 (11장)."""
    found = []
    for path in files(target):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for default in node.args.defaults:
                if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                    found.append(f"{path.name}:{node.lineno} {node.name}")
    return found


def bare_excepts(target: Path) -> list[str]:
    """모든 예외를 통째로 잡는 자리 (8장)."""
    found = []
    for path in files(target):
        for num, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "except Exception" in line or line.strip() == "except:":
                found.append(f"{path.name}:{num}")
    return found


def wide_lines(target: Path) -> list[str]:
    """리뷰 화면에서 잘려 보이는 줄."""
    found = []
    for path in files(target):
        for num, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if len(line) > LIMIT:
                found.append(f"{path.name}:{num} ({len(line)}칸)")
    return found


CHECKS = [("가변 기본 인자", mutable_defaults),
          ("통째로 잡는 예외", bare_excepts),
          ("긴 줄", wide_lines)]


def main() -> int:
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "reviewshop")
    print(f"검사 대상: {target}")
    bad = 0
    for label, check in CHECKS:
        found = check(target)
        print(f"  {label:16s} {'OK' if not found else str(len(found)) + '건'}")
        for item in found:
            print(f"      {item}")
        bad += len(found)
    print("  올려도 되는 상태" if bad == 0 else f"  먼저 볼 것 {bad}건")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
