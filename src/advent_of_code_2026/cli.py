import argparse
import sys

from .client import FetchError, fetch_input
from .config import ConfigError, project_root
from .scaffold import scaffold


def day_number(value: str) -> int:
    day = int(value)
    if not 1 <= day <= 25:
        raise argparse.ArgumentTypeError("day must be between 1 and 25")
    return day


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aoc")
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="scaffold a day and download its input")
    new.add_argument("day", type=day_number)
    new.add_argument(
        "--no-fetch", action="store_true", help="skip downloading the input"
    )

    fetch = sub.add_parser("fetch", help="download a day's input")
    fetch.add_argument("day", type=day_number)
    fetch.add_argument(
        "--force", action="store_true", help="re-download even if input.txt exists"
    )

    return parser


def run_fetch(day: int, force: bool = False) -> int:
    try:
        downloaded = fetch_input(day, force=force)
    except (ConfigError, FetchError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    if downloaded:
        print(f"Downloaded input for day {day}")
    else:
        print("Already downloaded (use --force to re-download)")
    return 0


def run_new(day: int, no_fetch: bool) -> int:
    try:
        created, skipped = scaffold(day)
    except ConfigError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    root = project_root()
    for path in created:
        print(f"created  {path.relative_to(root)}")
    for path in skipped:
        print(f"skipped  {path.relative_to(root)} (already exists)")
    if no_fetch:
        return 0
    return run_fetch(day)


def main(argv=None) -> None:
    args = build_parser().parse_args(argv)

    if args.command == "fetch":
        code = run_fetch(args.day, args.force)
    else:
        code = run_new(args.day, args.no_fetch)
    if code:
        sys.exit(code)
