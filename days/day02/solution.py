"""Advent of Code 2026 - Day 2."""

from pathlib import Path


def parse(text: str):
    raise NotImplementedError


def part1(data):
    raise NotImplementedError


def part2(data):
    raise NotImplementedError


def main() -> None:
    text = (Path(__file__).parent / "input.txt").read_text()
    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
