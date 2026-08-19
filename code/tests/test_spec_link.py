"""스펙과 코드를 잇는 접착제. 문서에 적힌 경계가 코드에 그대로 있는지 본다."""

import re
from datetime import date
from pathlib import Path

from reviewshop.refund_policy import FULL_DAYS, HALF_DAYS, refund_amount

SPEC = Path(__file__).resolve().parent.parent / "specs" / "refund.md"


def spec_days() -> list[int]:
    """스펙의 경계 표에서 날짜를 뽑는다."""
    text = SPEC.read_text(encoding="utf-8")
    table = text.split("## 경계")[1].split("## 안 하는 것")[0]
    return [int(n) for n in re.findall(r"(\d+)일", table)]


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
