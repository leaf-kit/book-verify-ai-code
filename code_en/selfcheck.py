"""The check I run on myself before pushing. Three of this book's moves, as code.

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
    """Functions with a list or a dict as a default (chapter 11)."""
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
    """Places that catch every exception at once (chapter 8)."""
    found = []
    for path in files(target):
        for num, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "except Exception" in line or line.strip() == "except:":
                found.append(f"{path.name}:{num}")
    return found


def wide_lines(target: Path) -> list[str]:
    """Lines that get cut off in the review pane."""
    found = []
    for path in files(target):
        for num, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if len(line) > LIMIT:
                found.append(f"{path.name}:{num} ({len(line)} cols)")
    return found


CHECKS = [("mutable default arg", mutable_defaults),
          ("catch-all except", bare_excepts),
          ("long line", wide_lines)]


def main() -> int:
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "reviewshop")
    print(f"checking: {target}")
    bad = 0
    for label, check in CHECKS:
        found = check(target)
        print(f"  {label:20s} {'OK' if not found else str(len(found)) + ' found'}")
        for item in found:
            print(f"      {item}")
        bad += len(found)
    print("  ready to push" if bad == 0 else f"  look at these first: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
