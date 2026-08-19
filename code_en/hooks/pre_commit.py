"""The check that runs by itself before a push. Called from .git/hooks/pre-commit."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def staged_python() -> list[Path]:
    """Only the Python files carried in this commit."""
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"],
        capture_output=True, text=True, check=True).stdout
    return [Path(line) for line in out.splitlines() if line.endswith(".py")]


def secrets_in(path: Path) -> list[str]:
    """Lines that look like secrets. This runs first because it cannot be undone."""
    marks = ("AKIA", "-----BEGIN", "password =", "SECRET_KEY =")
    found = []
    for num, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if any(mark in line for mark in marks):
            found.append(f"{path}:{num}")
    return found


def main() -> int:
    files = staged_python()
    if not files:
        return 0

    leaks = [hit for path in files if path.exists() for hit in secrets_in(path)]
    if leaks:
        print("Something here looks like a secret. Stopping the commit.")
        for hit in leaks:
            print(f"    {hit}")
        return 1

    done = subprocess.run([sys.executable, str(ROOT / "selfcheck.py"), "reviewshop"],
                          cwd=ROOT, capture_output=True, text=True)
    if done.returncode != 0:
        print(done.stdout, end="")
        print("Fix these and commit again. To skip: git commit --no-verify")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
