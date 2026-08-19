"""Shows what a test built on a mock actually checks."""

from unittest.mock import MagicMock

checkout = MagicMock(return_value={"id": "A1", "paid": True})
result = checkout({}, {}, "A1", "tshirt", 2, "card")

print("what the test checked", result["paid"], "this value came from the mock")
print("code that really ran ", "none")
print()
print("feed the mock any arguments at all and")
print("  result", MagicMock(return_value={"paid": True})(None, None)["paid"])
print("  the call is recorded too. the real function never ran a line.")
