"""올리기 전에 자동으로 도는 검사. .git/hooks/pre-commit 에서 부른다."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def staged_python() -> list[Path]:
    """이번 커밋에 담긴 파이썬 파일만 고른다."""
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"],
        capture_output=True, text=True, check=True).stdout
    return [Path(line) for line in out.splitlines() if line.endswith(".py")]


def secrets_in(path: Path) -> list[str]:
    """비밀값처럼 보이는 줄을 찾는다. 되돌릴 수 없는 사고라서 맨 앞에 둔다."""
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
        print("비밀값으로 보이는 줄이 있습니다. 커밋을 멈춥니다.")
        for hit in leaks:
            print(f"    {hit}")
        return 1

    done = subprocess.run([sys.executable, str(ROOT / "selfcheck.py"), "reviewshop"],
                          cwd=ROOT, capture_output=True, text=True)
    if done.returncode != 0:
        print(done.stdout, end="")
        print("고치고 다시 커밋하세요. 건너뛰려면 git commit --no-verify")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
