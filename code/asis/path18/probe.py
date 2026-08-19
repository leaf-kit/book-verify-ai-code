from asis.path18.looks_good import charge, find_price

got = find_price({"A": 1000}, "없는상품")
print("없는 상품 가격 ", got, type(got).__name__, "인데 반환 타입은 int 로 적혀 있다")
try:
    charge(0, None)
except Exception as e:
    print("결제 실패      ", type(e).__name__, e)
print("테스트가 확인한 것", "None 이 아니라는 것 하나")
