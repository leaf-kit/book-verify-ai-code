"""받은 산출물들이 지금도 그렇게 도는지 못 박아 둔다."""
from asis.path11.got import get_extension
from asis.path11.human import ext
from asis.path13.got import get_ext


def test_점_없는_이름을_통째로_확장자로_준다():
    assert get_extension("README") == "readme"
    assert get_ext("README") == "readme"


def test_사람이_쓴_쪽은_빈_문자열을_준다():
    assert ext("README") == ""


def test_숨김_파일에서도_같은_실수를_한다():
    assert get_extension(".gitignore") == "gitignore"
