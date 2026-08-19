# Review results

1. The type of `total` moves between int and float. Add type hints.
2. If `coupon_rate` is above 1 the total goes negative. Add a range check.
3. `item["price"]` can raise KeyError inside the loop. Use `.get()`.
4. The 1000 won member discount is hard coded. Pull it out into a constant.
5. A list comprehension with `sum()` would be more Pythonic.
