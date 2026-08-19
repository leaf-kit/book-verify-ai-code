"""검사를 붙이는 순서. 싼 것부터 돌리고 하나라도 걸리면 거기서 멈춘다."""

import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def stages(target: str) -> list[tuple[str, list[str]]]:
    return [
        ("형식과 이름", [sys.executable, "-m", "compileall", "-q", target]),
        ("셀프 체크", [sys.executable, "selfcheck.py", target]),
        ("테스트", [sys.executable, "-m", "pytest", "-q", "tests"]),
    ]


def run(name: str, cmd: list[str]) -> tuple[bool, float]:
    start = time.monotonic()
    done = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return done.returncode == 0, time.monotonic() - start


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else "reviewshop"
    for name, cmd in stages(target):
        ok, spent = run(name, cmd)
        print(f"{name:10s} {'통과' if ok else '실패'}  {spent:5.2f}초")
        if not ok:
            print("여기서 멈춥니다. 뒤 검사는 안 돌립니다.")
            return 1
    print("사람이 볼 차례입니다")
    return 0


if __name__ == "__main__":
    sys.exit(main())
