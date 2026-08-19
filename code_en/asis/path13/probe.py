"""Checks whether erasing the tells erased the defect too."""

from asis.path11.got import get_extension
from asis.path13.got import get_ext

for name in ("README", "photo.PNG", ".gitignore"):
    print(f"{name:12s} with tells {get_extension(name)!r:10s} erased {get_ext(name)!r}")
