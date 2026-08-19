from reviewshop.shipping import FREE_FROM, shipping_fee


def test_the_threshold_itself_ships_free():
    assert shipping_fee(FREE_FROM) == 0
    assert shipping_fee(FREE_FROM - 1) == 3_000
