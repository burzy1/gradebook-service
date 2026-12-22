from result import add_bonus, letter
from result import PASS_MARK, letter, passed

def test_letters() -> None:
    assert letter(90) == "A"
    assert letter(70) == "B"
    assert letter(55) == "C"
    assert letter(10) == "F"

def test_letter_boundaries() -> None:
    assert letter(80) == "A"
    assert letter(65) == "B"
    assert letter(50) == "C"

def test_passed() -> None:
    assert passed(PASS_MARK) is True
    assert passed(80) is True
    assert passed(49.9) is False

def test_add_bonus() -> None:
    assert add_bonus(80, 10) == 90
    assert add_bonus(95, 10) == 100
    assert add_bonus(100, 5) == 100