# Advent of Code 2026

Python solutions for [Advent of Code 2026](https://adventofcode.com/2026),
plus a small CLI (`aoc`) that scaffolds each day and downloads puzzle inputs.

## Setup

```
uv sync
```

Create a `.env` file in the repo root with your session cookie:

```
AOC_SESSION=<your session cookie>
```

To get the cookie, log in to adventofcode.com, open your browser's dev tools,
and copy the value of the `session` cookie (Application/Storage -> Cookies).
`.env` is gitignored. Treat the cookie like a password. It expires after about
a month, so replace it if downloads start failing with "Session cookie rejected".

You can set `AOC_SESSION` as an environment variable instead. It takes priority
over `.env`.

## Commands

```
uv run aoc new <day>              # scaffold days/dayNN and download its input
uv run aoc new <day> --no-fetch   # scaffold only
uv run aoc fetch <day>            # download input.txt (skips if it exists)
uv run aoc fetch <day> --force    # download again
```

`<day>` is 1-25. The year defaults to 2026. Override it with `AOC_YEAR`, for
example `AOC_YEAR=2025 uv run aoc fetch 1`.

Downloads follow AoC's automation guidelines: requests carry a descriptive
User-Agent, existing inputs are not re-downloaded without `--force`, and
fetching is refused before the puzzle unlocks (midnight US Eastern).

## Working on a day

1. `uv run aoc new 3`
2. Paste the puzzle's sample input into `days/day03/example.txt`.
3. Fill in the expected answers in `days/day03/test_solution.py` and remove
   the `skip` marks.
4. Implement `parse`, `part1` and `part2` in `days/day03/solution.py`.
5. Run the tests: `uv run pytest days/day03`
6. Run against your real input: `uv run python -m days.day03.solution`

`aoc new` never overwrites existing files.

## Layout

```
src/advent_of_code_2026/   CLI: cli.py, client.py, scaffold.py, config.py, templates/
days/dayNN/                solution.py, test_solution.py, example.txt, input.txt (gitignored)
tests/                     tests for the CLI tooling
```

Run all tests with `uv run pytest`.
