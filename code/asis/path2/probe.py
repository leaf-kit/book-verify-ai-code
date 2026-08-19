"""지문이 실제로 무엇을 하는지 불러 본다."""

from datetime import datetime, timedelta

from asis.path2.got import validate_coupon

expired = {"expires_at": datetime.now() - timedelta(days=1)}
used = {"used": True}
region = {"type": "region"}
broken = {"expires_at": "2026-12-31"}

print("만료된 쿠폰      ", validate_coupon(expired, 50_000))
print("이미 쓴 쿠폰     ", validate_coupon(used, 50_000))
print("지역 쿠폰        ", validate_coupon(region, 50_000))
print("만료일이 문자열  ", validate_coupon(broken, 50_000))
