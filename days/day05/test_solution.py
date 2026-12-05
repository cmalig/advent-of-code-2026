from pathlib import Path

from .solution import (
    appender,
    backspace,
    divider,
    multiplier,
    octet,
    parse,
    part1,
    part2,
    replacer,
)

EXAMPLE = (Path(__file__).parent / "example.txt").read_text()


def test_appender_zero():
    assert appender("[3]", 0) == 3


def test_appender_nonzero():
    assert appender("[3]", 3) == 33


def test_multiplier_zero():
    assert multiplier("[*11]", 0) == 0


def test_multiplier_nonzero():
    assert multiplier("[*11]", 123) == 1353


def test_divider_118():
    assert divider("[/7]", 118) == 16


def test_divider_16():
    assert divider("[/7]", 16) == 2


def test_replacer_zero():
    assert replacer("[0->8]", 0) == 8


def test_replacer_nonzero():
    assert replacer("[1->8]", 101) == 808


def test_octet_123():
    assert octet(123) == 173


def test_octet_173():
    assert octet(173) == 255


def test_backspace_123():
    assert backspace(123) == 12


def test_backspace_12():
    assert backspace(12) == 1


def test_backspace_1():
    assert backspace(1) == 0


def test_backspace_zero():
    assert backspace(0) == 0


def test_part1():
    assert part1(parse(EXAMPLE)) == 4268


def test_part2():
    assert part2(parse(EXAMPLE)) == 35332647


# [bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
