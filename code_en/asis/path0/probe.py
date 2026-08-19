"""Calls the function as received down the branches nobody walked."""

from datetime import datetime, timedelta

from asis.path0.got import calculate_refund

now = datetime.now()


def show(label, *args, **kwargs):
    print(f"{label:26s} {calculate_refund(*args, **kwargs)}")


show("past 30 days, member", 50000, now - timedelta(days=60), True)
show("bought in the future", 50000, now + timedelta(days=3), False)
show("33,333 won, halved", 33333, now - timedelta(days=20), False)
show("date is a string", 50000, "2026-03-01", False)
