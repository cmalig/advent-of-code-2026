"""Advent of Code 2026 - Day 2."""

from collections import Counter
from itertools import pairwise
from pathlib import Path


def parse(text: str):
    return text.strip()


def part1(data):
    colour_lookup = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
    data = "r" + data
    x = pairwise(data)
    ans = 0
    for pair in x:
        dist = colour_lookup[pair[1]] - colour_lookup[pair[0]]
        if dist <= 0:
            dist += 6
        ans += dist

    return ans


def part2(data):
    colours = ["r", "v", "b", "g", "y", "o"]
    counts = Counter(data)
    dist = 0
    cumul_swap = 0
    for colour in colours:
        if counts[colour] > 0:
            dist += ((counts[colour] - 1) * 6) + (6 - cumul_swap)
            cumul_swap = 1
        else:
            cumul_swap = cumul_swap + 1
    return dist


def main() -> None:
    text = (Path(__file__).parent / "input.txt").read_text()
    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
