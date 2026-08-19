from reviewshop.cart import DEFAULT_SETTINGS, add_item, make_settings


def test_두_번_불러도_섞이지_않는다():
    assert add_item("티셔츠") == ["티셔츠"]
    assert add_item("양말") == ["양말"]


def test_준_장바구니를_바꾸지_않는다():
    cart = ["티셔츠"]
    got = add_item("양말", cart)
    assert got == ["티셔츠", "양말"]
    assert cart == ["티셔츠"]


def test_사용자_설정을_바꿔도_기본값이_그대로다():
    user = make_settings()
    user["notify"]["sms"] = True
    assert DEFAULT_SETTINGS["notify"]["sms"] is False


def test_안쪽_dict_는_합쳐진다():
    user = make_settings({"notify": {"sms": True}})
    assert user["notify"] == {"email": True, "sms": True}
