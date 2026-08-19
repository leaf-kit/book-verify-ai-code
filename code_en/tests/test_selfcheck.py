"""Pins the output chapter 22 quotes. Self check and gate order."""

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
    assert "ready to push" in done.stdout


def test_received_code_trips_mutable_default():
    done = run(["selfcheck.py", "asis/path41"])
    assert done.returncode == 1
    assert "add_item" in done.stdout


def test_received_code_trips_bare_except():
    done = run(["selfcheck.py", "asis/path32"])
    assert done.returncode == 1
    assert "catch-all except" in done.stdout


def test_gate_order_stops_at_first_failure():
    done = run(["ci/gate_order.py", "asis/path41"])
    assert done.returncode == 1
    assert "Stopping here" in done.stdout
    assert "tests" not in done.stdout.split("Stopping")[0].split("self check")[1]
