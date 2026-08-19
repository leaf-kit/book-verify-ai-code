"""Pins down that the code as received still behaves the way the book says.

If this test breaks, the book is wrong. Fix the book, not got.py.
"""
from datetime import datetime, timedelta

from asis.path0.got import calculate_refund

NOW = datetime.now()


def test_a_member_past_thirty_days_still_gets_the_shipping_fee():
    got = calculate_refund(50000, NOW - timedelta(days=60), True)
    assert got == 3000.0


def test_an_order_bought_in_the_future_is_refunded_in_full():
    got = calculate_refund(50000, NOW + timedelta(days=3), False)
    assert got == 50000.0


def test_half_of_an_odd_amount_becomes_half_a_won():
    got = calculate_refund(33333, NOW - timedelta(days=20), False)
    assert got == 16666.5


def test_a_string_date_quietly_returns_zero():
    got = calculate_refund(50000, "2026-03-01", False)
    assert got == 0.0
