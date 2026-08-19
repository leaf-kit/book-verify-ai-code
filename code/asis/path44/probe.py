"""두 번 부르기와 동시에 부르기를 나눠 본다."""

import threading

from asis.path44.got import redeem


def fresh():
    return {"WELCOME": {"used": False}}, [], []


coupons, log, notes = fresh()
print("첫 번째 호출 ", redeem(coupons, log, notes, "WELCOME", "민수"))
print("두 번째 호출 ", redeem(coupons, log, notes, "WELCOME", "민수"))
print("사용 기록    ", len(log), "건, 알림", len(notes), "건")

coupons, log, notes = fresh()
args = (coupons, log, notes, "WELCOME")
threads = [threading.Thread(target=redeem, args=(*args, f"사용자{i}"))
           for i in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print()
print("동시에 두 번 ", "사용 기록", len(log), "건, 알림", len(notes), "건")
print("쿠폰 상태    ", coupons["WELCOME"], "한 장짜리 쿠폰이 두 번 쓰였습니다")
