from reviewshop.shipping import FREE_FROM, shipping_fee


def test_기준값_자신은_무료다():
    assert shipping_fee(FREE_FROM) == 0
    assert shipping_fee(FREE_FROM - 1) == 3_000
