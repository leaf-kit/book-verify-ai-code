"""지문을 지운 코드가 결함까지 지웠는지 본다."""

from asis.path11.got import get_extension
from asis.path13.got import get_ext

for name in ("README", "photo.PNG", ".gitignore"):
    print(f"{name:12s} 지문 있는 쪽 {get_extension(name)!r:10s} 지운 쪽 {get_ext(name)!r}")
