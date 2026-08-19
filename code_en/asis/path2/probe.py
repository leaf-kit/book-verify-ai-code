"""Calls the code to see what the tells actually do."""

from datetime import datetime, timedelta

from asis.path2.got import validate_coupon

expired = {"expires_at": datetime.now() - timedelta(days=1)}
used = {"used": True}
region = {"type": "region"}
broken = {"expires_at": "2026-12-31"}

print("expired coupon   ", validate_coupon(expired, 50_000))
print("already used     ", validate_coupon(used, 50_000))
print("region coupon    ", validate_coupon(region, 50_000))
print("expiry is a string", validate_coupon(broken, 50_000))
