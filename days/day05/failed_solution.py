"""Advent of Code 2026 - Day 5."""

from itertools import combinations_with_replacement
from pathlib import Path


def parse(text: str):
    return text.strip().split(" ")


def appender(instruction: str, ans: int) -> int:
    value = instruction[1:-1]
    if ans == 0:
        return int(value)
    return int(str(ans) + value)


def multiplier(instruction: str, ans: int) -> int:
    return int(instruction[2:-1]) * ans


def divider(instruction: str, ans: int) -> int:
    return ans // int(instruction[2:-1])


def replacer(instruction: str, ans: int) -> int:
    a = instruction[1 : instruction.index("-")]
    b = instruction[instruction.index(">") + 1 : -1]
    return int(str(ans).replace(a, b))


def octet(ans: int) -> int:
    return int(oct(ans)[2:])


def backspace(ans: int) -> int:
    if ans < 10:
        return 0
    return int(str(ans)[:-1])


def part1(data):
    print(data)
    ans = 0
    for set_size in range(1, 4):
        if set_size == 1:
            for d in data:
                if any(c in d for c in ["*", "/", "->", "oct", "bksp"]):
                    break
                else:
                    ans += int(d[1:-1])

        else:
            combos = combinations_with_replacement(data, set_size)
            for combo in combos:
                subans = 0
                print(f"testing combo {combo}")
                if any(c in combo for c in ["*", "/", "->", "oct", "bksp"]):
                    break
                for i in combo:
                    print(f"testing {i}")
                    if "*" in i:
                        subans = multiplier(i, subans)
                    elif "/" in i:
                        subans = divider(i, subans)
                    elif "->" in i:
                        subans = replacer(i, subans)
                    elif "oct" in i:
                        subans = octet(subans)
                    elif "bksp" in i:
                        subans = backspace(subans)
                    else:
                        subans = appender(i, subans)
                print(f"subans = {subans}")
                ans += subans
    return ans


def part2(data):
    raise NotImplementedError


def main() -> None:
    text = (Path(__file__).parent / "input.txt").read_text()
    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
