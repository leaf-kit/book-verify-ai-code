"""두 파일을 같이 놓고 본다."""

from asis.path60.cart_page import display_fee, shipping_message
from asis.path60.order_api import shipping_fee

for subtotal in (29_000, 35_000, 50_000):
    api = shipping_fee(subtotal)
    page = display_fee(subtotal)
    mark = "" if api == page else "   <-- 화면과 결제가 다릅니다"
    print(f"{subtotal:,}원   결제 {api:,}원   화면 {page:,}원{mark}")

print()
print("35,000원 화면 안내:", shipping_message(35_000))
print("그런데 실제 결제는:", shipping_fee(35_000), "원")
