"""두 번 부르면 무슨 일이 나는지 본다."""

from asis.path41.got import DEFAULT_SETTINGS, add_item, make_settings

print("첫 번째 손님 ", add_item("티셔츠"))
print("두 번째 손님 ", add_item("양말"), "남의 물건이 들어 있습니다")
print()
user = make_settings()
user["notify"]["sms"] = True
print("이 사용자 설정  ", user["notify"])
print("기본 설정      ", DEFAULT_SETTINGS["notify"], "기본값이 바뀌었습니다")
