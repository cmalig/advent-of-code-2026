"""Advent of Code 2026 - Day 1."""

from collections import Counter
from functools import reduce
from operator import mul
from pathlib import Path


def parse(text: str):
    return [int(line) for line in text.splitlines() if line.strip()]


def part1(data):
    counts = Counter(data)
    most_common = counts.most_common(3)
    most_common_keys = [a[0] for a in most_common]
    return reduce(mul, most_common_keys, 1)


def part2(data):
    counts = Counter(data)
    most_common = counts.most_common()
    least_common_keys = [a[0] for a in most_common[-3:]]
    return reduce(mul, least_common_keys, 1)


def main() -> None:
    text = (Path(__file__).parent / "input.txt").read_text()
    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
