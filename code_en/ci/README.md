# ci

**The order the checks run in**

Cheapest check first, and it stops at the first failure. People come last.

| File | What it is |
|---|---|
| `__init__.py` | Package marker |
| `gate_order.py` | The order the checks run in. Cheapest first, and stop at the first failure. |
