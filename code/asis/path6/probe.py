"""두 함수를 같은 상황에 넣어 본다."""

from asis.path6.got import deduct_stock
from asis.path6.human import take

stock = {"apple": 3}
print("없는 상품, 받은 코드   ", deduct_stock(stock, "banana", 1))
try:
    take(stock, "banana", 1)
except Exception as e:
    print("없는 상품, 사람 코드   ", type(e).__name__)

print("0개 빼기, 받은 코드    ", deduct_stock(stock, "apple", 0), stock)
print("음수 빼기, 받은 코드   ", deduct_stock(stock, "apple", -5), stock)
