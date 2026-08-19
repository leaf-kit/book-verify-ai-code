def get_ext(fn):
    # 확장자 추출
    try:
        return fn.split(".")[-1].lower()
    except Exception:
        return None


def fmt_dur(s):
    m = s // 60
    r = s % 60
    return f"{m}분 {r}초"
