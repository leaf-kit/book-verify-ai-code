"""받은 테스트를 틀린 판에도 돌려 본다."""

from asis.path66 import got_tests
from asis.path66.calc import shipping_fee, shipping_fee_buggy

TESTS = [got_tests.test_shipping_fee_returns_zero_for_large_orders,
         got_tests.test_shipping_fee_returns_fee_for_small_orders,
         got_tests.test_shipping_fee_uses_threshold]


def run(fn, label):
    passed = 0
    for test in TESTS:
        try:
            test(fn)
            passed += 1
        except AssertionError:
            pass
    print(f"{label:12s} 통과 {passed}/{len(TESTS)}")


run(shipping_fee, "맞는 판")
run(shipping_fee_buggy, "틀린 판")
print()
print("틀린 판이 실제로 틀리는 값:")
ok, bad = shipping_fee(30_000), shipping_fee_buggy(30_000)
print(f"  30,000원  맞는 판 {ok}원   틀린 판 {bad}원")
