from reviewshop.cart import DEFAULT_SETTINGS, add_item, make_settings


def test_two_calls_do_not_bleed_into_each_other():
    assert add_item("tshirt") == ["tshirt"]
    assert add_item("socks") == ["socks"]


def test_the_cart_that_was_passed_in_is_not_changed():
    cart = ["tshirt"]
    got = add_item("socks", cart)
    assert got == ["tshirt", "socks"]
    assert cart == ["tshirt"]


def test_changing_user_settings_leaves_the_defaults_alone():
    user = make_settings()
    user["notify"]["sms"] = True
    assert DEFAULT_SETTINGS["notify"]["sms"] is False


def test_the_inner_dict_is_merged():
    user = make_settings({"notify": {"sms": True}})
    assert user["notify"] == {"email": True, "sms": True}
