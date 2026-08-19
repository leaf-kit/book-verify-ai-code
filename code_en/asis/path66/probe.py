"""Runs the received tests against the wrong version too."""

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
    print(f"{label:16s} passed {passed}/{len(TESTS)}")


run(shipping_fee, "right version")
run(shipping_fee_buggy, "wrong version")
print()
print("the value the wrong version actually gets wrong:")
ok, bad = shipping_fee(30_000), shipping_fee_buggy(30_000)
print(f"  30,000 won  right {ok}   wrong {bad}")
