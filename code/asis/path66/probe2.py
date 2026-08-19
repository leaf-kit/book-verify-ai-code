"""목으로 만든 테스트가 무엇을 확인하는지 본다."""

from unittest.mock import MagicMock

checkout = MagicMock(return_value={"id": "A1", "paid": True})
result = checkout({}, {}, "A1", "티셔츠", 2, "card")

print("테스트가 확인한 것 ", result["paid"], "이 값은 목이 돌려준 값입니다")
print("실제로 돈 코드     ", "없음")
print()
print("목에 아무 인자나 넣어도")
print("  결과", MagicMock(return_value={"paid": True})(None, None)["paid"])
print("  호출 기록도 남습니다. 진짜 함수는 한 줄도 안 돌았고요.")
