from asis.path18.looks_good import charge, find_price

got = find_price({"A": 1000}, "NOSUCHSKU")
print("price of a missing sku", got, type(got).__name__, "but the return type says int")
try:
    charge(0, None)
except Exception as e:
    print("payment failure       ", type(e).__name__, e)
print("what the test checked ", "one thing, that it is not None")
