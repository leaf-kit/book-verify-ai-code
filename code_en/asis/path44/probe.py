"""Separates calling twice from calling at the same time."""

import threading

from asis.path44.got import redeem


def fresh():
    return {"WELCOME": {"used": False}}, [], []


coupons, log, notes = fresh()
print("first call  ", redeem(coupons, log, notes, "WELCOME", "minsu"))
print("second call ", redeem(coupons, log, notes, "WELCOME", "minsu"))
print("redeem log  ", len(log), "entries, notifications", len(notes))

coupons, log, notes = fresh()
args = (coupons, log, notes, "WELCOME")
threads = [threading.Thread(target=redeem, args=(*args, f"user{i}"))
           for i in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print()
print("twice at once", "redeem log", len(log), "entries, notifications", len(notes))
print("coupon state ", coupons["WELCOME"], "a single-use coupon went out twice")
