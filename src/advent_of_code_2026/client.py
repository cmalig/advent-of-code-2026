from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx

from .config import day_dir, get_session, get_year

USER_AGENT = "github.com/cmalig/advent-of-code-2026 (cmaligeorges@gmail.com)"
EASTERN = ZoneInfo("America/New_York")


class FetchError(Exception):
    """Raised when an input can't be downloaded."""


def input_url(year: int, day: int) -> str:
    return f"https://adventofcode.com/{year}/day/{day}/input"


def unlock_time(year: int, day: int) -> datetime:
    return datetime(year, 12, day, tzinfo=EASTERN)


def fetch_input(
    day: int,
    *,
    year: int | None = None,
    root: Path | None = None,
    force: bool = False,
    client: httpx.Client | None = None,
    now: datetime | None = None,
) -> bool:
    year = year if year is not None else get_year()
    target = day_dir(day, root) / "input.txt"

    if target.exists() and not force:
        return False
    current = now if now is not None else datetime.now(EASTERN)
    unlocks = unlock_time(year, day)
    if current < unlocks:
        raise FetchError(f"Day {day} unlocks at {unlocks:%Y-%m-%d %H:%M %Z}")
    session = get_session(root)
    headers = {"Cookie": f"session={session}", "User-Agent": USER_AGENT}

    owns_client = client is None
    client = client or httpx.Client()
    try:
        response = client.get(input_url(year, day), headers=headers)
    finally:
        if owns_client:
            client.close()
    if response.status_code in (400, 401, 403):
        raise FetchError("Session cookie rejected. Check AOC_SESSION.")
    if response.status_code == 404:
        raise FetchError(f"Day {day} not found for {year}.")
    if response.status_code != 200:
        raise FetchError(f"Unexpected status {response.status_code}.")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(response.text)
    return True
