from pathlib import Path

from .solution import parse, part1, part2

EXAMPLE = (Path(__file__).parent / "example.txt").read_text()

EXAMPLE2 = (Path(__file__).parent / "example2.txt").read_text()


def test_part1():
    assert part1(parse(EXAMPLE)) == 22


# @pytest.mark.skip(reason="fill in example.txt and the expected answer")
def test_part2():
    assert part2(parse(EXAMPLE2)) == 16
