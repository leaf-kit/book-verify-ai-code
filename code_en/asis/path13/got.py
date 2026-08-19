def get_ext(fn):
    # pull the extension
    try:
        return fn.split(".")[-1].lower()
    except Exception:
        return None


def fmt_dur(s):
    m = s // 60
    r = s % 60
    return f"{m}m {r}s"
