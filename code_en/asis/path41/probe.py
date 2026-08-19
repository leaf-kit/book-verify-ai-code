"""Shows what happens on the second call."""

from asis.path41.got import DEFAULT_SETTINGS, add_item, make_settings

print("first customer ", add_item("tshirt"))
print("second customer", add_item("socks"), "someone else's item is in there")
print()
user = make_settings()
user["notify"]["sms"] = True
print("this user's settings", user["notify"])
print("the defaults        ", DEFAULT_SETTINGS["notify"], "the default changed")
