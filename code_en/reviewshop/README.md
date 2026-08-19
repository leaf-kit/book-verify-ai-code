# reviewshop

**Where the rewritten code lives**

Everything the book shows under write it this way lives here.
The code as received is in `asis/`. This folder is its counterpart.

| File | What it is |
|---|---|
| `__init__.py` | Package marker |
| `cart.py` | Cart and settings. A fresh one is built on every call. |
| `cart_total.py` | Cart total. It carries the edge the tool did not catch. |
| `checkout.py` | Checkout. Every check runs first, then one write at the end. |
| `coupon.py` | Coupon check. A refusal and an error are two different things. |
| `enrich.py` | Attaching product names to orders. The lookup is left to a dict. |
| `inventory.py` | Stock. Unknown items and negative counts are both refused. |
| `money.py` | Money is counted in whole won only. Chapter 6 explains why. |
| `order.py` | Order status. Impossible combinations are not waved through. |
| `paging.py` | Paging and truncation. The end values are written into the code. |
| `points.py` | Reward points. The edges were written out in words before any code. |
| `policy.py` | The one place a value is decided. Cart page and checkout both read here. |
| `pricing.py` | Pricing. Missing and zero are treated as different things. |
| `redeem.py` | Coupon redemption. It only changes state. The caller sends the notice. |
| `refund.py` | Refund amount. First seen in chapter 1, revisited many times after. |
| `refund_policy.py` | Refund policy. Copied straight from the tightened spec. |
| `search.py` | Order search. Values from outside stay values. |
| `shipping.py` | Shipping fee. The free threshold is inclusive. |
| `shipping_fee.py` | Shipping fee. Shaped to match the other files in this repository. |
| `stats.py` | Order statistics. An unknown status is reported to the caller. |
