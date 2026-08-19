"""The glue between spec and code. Are the written edges really in the code."""

import re
from datetime import date
from pathlib import Path

from reviewshop.refund_policy import FULL_DAYS, HALF_DAYS, refund_amount

SPEC = Path(__file__).resolve().parent.parent / "specs" / "refund.md"


def spec_days() -> list[int]:
    """Pulls the day counts out of the spec's boundary table."""
    text = SPEC.read_text(encoding="utf-8")
    table = text.split("## Boundaries")[1].split("## What it does not")[0]
    return [int(n) for n in re.findall(r"(\d+)", table)]


def test_spec_declares_the_same_boundaries_as_the_code():
    days = spec_days()
    assert FULL_DAYS in days
    assert HALF_DAYS in days


def test_spec_boundaries_behave_as_written():
    ordered = date(2026, 8, 1)
    assert refund_amount(10_000, ordered, date(2026, 8, 8)) == 10_000
    assert refund_amount(10_000, ordered, date(2026, 8, 9)) == 5_000
    assert refund_amount(10_001, ordered, date(2026, 8, 9)) == 5_000
    assert refund_amount(10_000, ordered, date(2026, 8, 31)) == 5_000
    assert refund_amount(10_000, ordered, date(2026, 9, 1)) == 0


def test_spec_says_errors_are_raised_not_returned():
    assert "ValueError" in SPEC.read_text(encoding="utf-8")
