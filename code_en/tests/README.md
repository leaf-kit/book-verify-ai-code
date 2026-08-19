# tests

**The tests that prove the code above actually runs**

Every number printed in the book is held in place by these tests.
They also pin down how the received code behaves today. If one breaks, fix the book, not the code.

| File | What it is |
|---|---|
| `__init__.py` | Package marker |
| `test_asis_g00.py` | Pins down that the code as received still behaves the way the book says. |
| `test_asis_p011.py` | Pins down that the received outputs still behave the way the book says. |
| `test_cart.py` | Tests |
| `test_cart_asis.py` | The output we passed gets pinned too. This code is used exactly as received. |
| `test_cart_total.py` | Tests |
| `test_checkout.py` | Tests |
| `test_coupon.py` | Tests |
| `test_delivery.py` | Tests |
| `test_enrich.py` | Tests |
| `test_final_amount.py` | The tests arrived first. They stayed as received and the code matched them. |
| `test_inventory.py` | Tests |
| `test_metrics.py` | Pins the two numbers quoted in 22.3. |
| `test_money.py` | Tests |
| `test_order.py` | Tests |
| `test_paging.py` | Tests |
| `test_points.py` | Tests |
| `test_policy.py` | Tests |
| `test_pricing.py` | Tests |
| `test_redeem.py` | Tests |
| `test_refund.py` | Tests |
| `test_refund_policy.py` | Tests |
| `test_search.py` | Tests |
| `test_selfcheck.py` | Pins the output chapter 22 quotes. Self check and gate order. |
| `test_shipping.py` | Tests |
| `test_shipping_fee.py` | Shipping fee. Two boundary values and one remote region. |
| `test_spec_link.py` | The glue between spec and code. Are the written edges really in the code. |
| `test_stats.py` | Tests |
