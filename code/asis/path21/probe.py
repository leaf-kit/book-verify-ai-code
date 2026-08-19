"""모르는 등급이 들어왔을 때 둘이 어떻게 다른지 본다."""

from asis.path21.got_a import shipping_fee as fee_a
from asis.path21.got_b import shipping_fee as fee_b

print("A 모르는 등급 ", fee_a("VIP"), "원. 조용히 일반 요금이 나갑니다")
try:
    fee_b("VIP")
except ValueError as e:
    print("B 모르는 등급 ", type(e).__name__, e)
print("A 등급 추가   함수 본문에 elif 한 덩이를 넣습니다")
print("B 등급 추가   표에 한 줄을 넣습니다")
