import argparse
import sys
from .client import fetch_input, FetchError
from .config import ConfigError


def day_number(value: str) -> int:
    day = int(value)
    if not 1 <= day <= 25:
        raise argparse.ArgumentTypeError("day must be between 1 and 25")
    return day


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aoc")
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="scaffold a day")
    new.add_argument("day", type=day_number)

    fetch = sub.add_parser("fetch", help="download a day's input")
    fetch.add_argument("day", type=day_number)
    fetch.add_argument("--force", action="store_true")

    return parser


def main(argv=None) -> None:
    args = build_parser().parse_args(argv)

    if args.command == "fetch":
        try:
            downloaded = fetch_input(args.day, force=args.force)
        except (ConfigError, FetchError) as e:
            print(f"error: {e}", file=sys.stderr)
            sys.exit(1)
        if downloaded:
            print(f"Downloaded input for day {args.day}")
        else:
            print("Already downloaded (use --force to re-download)")
    else:
        print(f"{args.command} day {args.day}")
