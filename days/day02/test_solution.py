from pathlib import Path

import pytest

from .solution import parse, part1, part2

EXAMPLE = (Path(__file__).parent / "example.txt").read_text()


@pytest.mark.parametrize(
    "text, expected",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part1(text, expected):
    assert part1(parse(text)) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part2(text, expected):
    assert part2(parse(text)) == expected
