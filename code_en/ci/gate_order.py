"""The order the checks run in. Cheapest first, and stop at the first failure."""

import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def stages(target: str) -> list[tuple[str, list[str]]]:
    return [
        ("format and names", [sys.executable, "-m", "compileall", "-q", target]),
        ("self check", [sys.executable, "selfcheck.py", target]),
        ("tests", [sys.executable, "-m", "pytest", "-q", "tests"]),
    ]


def run(name: str, cmd: list[str]) -> tuple[bool, float]:
    start = time.monotonic()
    done = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return done.returncode == 0, time.monotonic() - start


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "reviewshop"
    for name, cmd in stages(target):
        ok, spent = run(name, cmd)
        print(f"{name:17s} {'pass' if ok else 'fail'}  {spent:5.2f}s")
        if not ok:
            print("Stopping here. The later checks do not run.")
            return 1
    print("Your turn to look")
    return 0


if __name__ == "__main__":
    sys.exit(main())
