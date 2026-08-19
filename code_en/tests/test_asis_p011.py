"""Pins down that the received outputs still behave the way the book says."""
from asis.path11.got import get_extension
from asis.path11.human import ext
from asis.path13.got import get_ext


def test_a_name_without_a_dot_becomes_its_own_extension():
    assert get_extension("README") == "readme"
    assert get_ext("README") == "readme"


def test_the_human_written_one_returns_an_empty_string():
    assert ext("README") == ""


def test_the_same_mistake_shows_up_on_dotfiles():
    assert get_extension(".gitignore") == "gitignore"
