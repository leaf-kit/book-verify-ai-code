"""Written by a colleague given the same request. Left unpolished."""

import re


def nums(s):
    return [int(x) for x in re.findall(r"\d+", s)]


def chunks(xs, n):
    if n < 1:
        raise ValueError("n must be at least 1")
    return [xs[i:i + n] for i in range(0, len(xs), n)]


def ext(name):
    # no dot means no extension
    if "." not in name:
        return ""
    return name.rsplit(".", 1)[1].lower()


def mmss(sec):
    return f"{sec // 60}:{sec % 60:02d}"
