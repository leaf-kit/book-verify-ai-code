import threading

import pytest

from reviewshop.redeem import AlreadyUsed, redeem


def test_only_the_first_call_succeeds():
    coupons = {"WELCOME": {"used": False}}
    assert redeem(coupons, "WELCOME", "minsu")["user"] == "minsu"
    with pytest.raises(AlreadyUsed):
        redeem(coupons, "WELCOME", "minsu")


def test_an_unknown_coupon_is_a_different_exception():
    with pytest.raises(KeyError):
        redeem({}, "NOPE", "minsu")


def test_eight_at_once_still_redeems_once():
    coupons = {"WELCOME": {"used": False}}
    wins = []

    def try_redeem(name):
        try:
            wins.append(redeem(coupons, "WELCOME", name))
        except AlreadyUsed:
            pass

    threads = [threading.Thread(target=try_redeem, args=(f"u{i}",)) for i in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(wins) == 1
