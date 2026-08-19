"""22장이 인용한 출력을 고정한다. 셀프 체크와 순서 검사."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], cwd=ROOT,
                          capture_output=True, text=True)


def test_clean_repo_passes():
    done = run(["selfcheck.py", "reviewshop"])
    assert done.returncode == 0
    assert "올려도 되는 상태" in done.stdout


def test_received_code_trips_mutable_default():
    done = run(["selfcheck.py", "asis/path41"])
    assert done.returncode == 1
    assert "add_item" in done.stdout


def test_received_code_trips_bare_except():
    done = run(["selfcheck.py", "asis/path32"])
    assert done.returncode == 1
    assert "통째로 잡는 예외" in done.stdout


def test_gate_order_stops_at_first_failure():
    done = run(["ci/gate_order.py", "asis/path41"])
    assert done.returncode == 1
    assert "여기서 멈춥니다" in done.stdout
    assert "테스트" not in done.stdout.split("여기서")[0].split("셀프 체크")[1]
