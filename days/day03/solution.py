"""Advent of Code 2026 - Day 3."""

from itertools import combinations
from pathlib import Path


def parse(text: str):
    return [list(line) for line in text.splitlines() if line.strip()]


def part1(data):
    coords = [[x for x, value in enumerate(row) if value == "#"] for row in data]
    squares = 0
    while len(coords) > 1:
        while len(coords[0]) > 1:
            test1 = coords[0][0]
            for test2 in coords[0][1:]:
                try:
                    if (
                        test1 in coords[test2 - test1]
                        and test2 in coords[test2 - test1]
                    ):
                        squares += 1
                except IndexError:
                    continue
            coords[0].pop(0)
        coords.pop(0)
    return squares


def part2(data):
    coords = [
        (y, x)
        for y, row in enumerate(data)
        for x, value in enumerate(row)
        if value == "#"
    ]
    coord_set = set(coords)
    coord_combos = list(combinations(coords, 2))
    squares = 0
    for combo in coord_combos:
        a, b = combo[0], combo[1]
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        c = (b[0] - dy, b[1] + dx)
        d = (a[0] - dy, a[1] + dx)
        if c in coord_set and d in coord_set:
            squares += 1
    return squares // 2


def main() -> None:
    text = (Path(__file__).parent / "input.txt").read_text()
    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
