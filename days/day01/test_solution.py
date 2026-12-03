from pathlib import Path

# import pytest
from .solution import parse, part1, part2

EXAMPLE = (Path(__file__).parent / "example.txt").read_text()


# @pytest.mark.skip(reason="fill in example.txt and the expected answer")
def test_part1():
    assert part1(parse(EXAMPLE)) == 186276


# @pytest.mark.skip(reason="fill in example.txt and the expected answer")
def test_part2():
    assert part2(parse(EXAMPLE)) == 193050
