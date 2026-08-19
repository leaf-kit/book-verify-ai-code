import threading

import pytest

from reviewshop.redeem import AlreadyUsed, redeem


def test_한_번만_성공한다():
    coupons = {"WELCOME": {"used": False}}
    assert redeem(coupons, "WELCOME", "민수")["user"] == "민수"
    with pytest.raises(AlreadyUsed):
        redeem(coupons, "WELCOME", "민수")


def test_없는_쿠폰은_다른_예외다():
    with pytest.raises(KeyError):
        redeem({}, "NOPE", "민수")


def test_동시에_들어와도_한_번만_쓰인다():
    coupons = {"WELCOME": {"used": False}}
    wins = []

    def try_redeem(name):
        try:
            wins.append(redeem(coupons, "WELCOME", name))
        except AlreadyUsed:
            pass

    threads = [threading.Thread(target=try_redeem, args=(f"사용자{i}",)) for i in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(wins) == 1
