"""Advent of Code 2026 - Day 4."""

from itertools import combinations
from pathlib import Path
from textwrap import wrap


def parse(text: str):
    return [line for line in text.splitlines() if line.strip()]


def match(a, b):
    return all(x == y or x == "?" or y == "?" for x, y in zip(a, b))


def part1(data):
    ans = 0
    for barcode in data:
        b_length = len(barcode)
        full_match = True
        for f in range(1, b_length):
            chunks = wrap(barcode, width=f)
            chunks[-1] = chunks[-1].ljust(f, "?")
            chunk_combos = list(combinations(chunks, 2))
            matched = True
            for combo in chunk_combos:
                if not match(combo[0], combo[1]):
                    matched = False
                    break
            if matched:
                ans += f
                full_match = False
                break
        if full_match:
            ans += b_length

    return ans


def part2(data):
    barcode = "".join(data)
    b_length = len(barcode)
    start = 0
    for colour in ["r", "o", "y", "g", "b", "v"]:
        if colour in barcode:
            start += 1
    full_match = True
    for f in range(start, b_length):
        chunks = wrap(barcode, width=f)
        chunks[-1] = chunks[-1].ljust(f, "?")
        chunk_combos = list(combinations(chunks, 2))
        matched = True
        for combo in chunk_combos:
            if not match(combo[0], combo[1]):
                matched = False
                break
        if matched:
            return f
            break
    if full_match:
        return b_length


def main() -> None:
    text = (Path(__file__).parent / "input.txt").read_text()
    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
