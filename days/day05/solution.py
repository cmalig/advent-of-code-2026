"""Advent of Code 2026 - Day 5."""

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
    # e.g. [9] [*9] [/2] [1->9] [oct] [bksp]
    # input [*5] [6] [0->9] [/3] [1->9] [bksp] [oct] [*6] [7]
    # in order for a combo to return a value, it has to have a append or replace instruction
    # the replace has to be replacing 0 with something
    # lets evaluate the 1 button press combos first
    ans = set()
    starters = []
    for d in data:
        if any(c in d for c in "*/ob"):
            continue
        elif "0->" in d:
            op = int(d[d.index(">") + 1 : -1])
            ans.add(op)
            starters.append(op)
        elif "->" in d:
            continue
        else:
            op = int(d[1:-1])
            ans.add(op)
            starters.append(op)
    print(f"starters found = {starters} ans is now {ans}")
    # test combos of 1
    for s in starters:
        for d in data:
            if "*" in d:
                ans.add(multiplier(d, s))
            elif "/" in d:
                ans.add(divider(d, s))
            elif "->" in d:
                ans.add(replacer(d, s))
            elif "oct" in d:
                ans.add(octet(s))
            elif "bksp" in d:
                ans.add(backspace(s))
            else:
                ans.add(appender(d, s))
    print(f"running 2 button combos ans is now {ans}")
    l = set()
    for a in ans:
        for d in data:
            if "*" in d:
                l.add(multiplier(d, a))
            elif "/" in d:
                l.add(divider(d, a))
            elif "->" in d:
                l.add(replacer(d, a))
            elif "oct" in d:
                l.add(octet(a))
            elif "bksp" in d:
                l.add(backspace(a))
            else:
                l.add(appender(d, a))
    ans = ans.union(l)
    print(f"running 3 button combos ans is now {ans}")

    return sum(ans)


def part2(data):
    ans = set()
    tree = set()
    for d in data:
        if any(c in d for c in "*/ob"):
            continue
        elif "0->" in d:
            op = int(d[d.index(">") + 1 : -1])
            ans.add(op)
            tree.add(op)
        elif "->" in d:
            continue
        else:
            op = int(d[1:-1])
            ans.add(op)
            tree.add(op)
    r = set()
    while True:
        for t in tree:
            for d in data:
                if "*" in d:
                    r.add(multiplier(d, t))
                elif "/" in d:
                    r.add(divider(d, t))
                elif "->" in d:
                    r.add(replacer(d, t))
                elif "oct" in d:
                    r.add(octet(t))
                elif "bksp" in d:
                    r.add(backspace(t))
                else:
                    r.add(appender(d, t))
        # prune what is too long
        tree = {n for n in r if n < 10000}
        new_ans = ans.union(tree)
        if new_ans == ans:
            return sum(ans)
        else:
            ans = new_ans


def main() -> None:
    text = (Path(__file__).parent / "input.txt").read_text()
    data = parse(text)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
