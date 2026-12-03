from datetime import datetime

import httpx
import pytest

from advent_of_code_2026.client import (
    EASTERN,
    USER_AGENT,
    FetchError,
    fetch_input,
    input_url,
    unlock_time,
)


def make_client(status=200, text="puzzle input\n", seen=None):
    def handler(request: httpx.Request) -> httpx.Response:
        if seen is not None:
            seen.append(request)
        return httpx.Response(status, text=text)

    return httpx.Client(transport=httpx.MockTransport(handler))


AFTER = datetime(2026, 12, 5, 12, tzinfo=EASTERN)


def test_fetch_writes_file(monkeypatch, tmp_path):
    monkeypatch.setenv("AOC_SESSION", "testcookie")
    result = fetch_input(1, year=2026, root=tmp_path, client=make_client(), now=AFTER)
    assert result is True
    assert (tmp_path / "days" / "day01" / "input.txt").read_text() == "puzzle input\n"


@pytest.fixture(autouse=True)
def cookie(monkeypatch):
    monkeypatch.setenv("AOC_SESSION", "testcookie")


def input_file(tmp_path, day=1):
    return tmp_path / "days" / f"day{day:02d}" / "input.txt"


def test_input_url():
    assert input_url(2026, 3) == "https://adventofcode.com/2026/day/3/input"


def test_unlock_time_is_midnight_eastern():
    t = unlock_time(2026, 3)
    assert (t.month, t.day, t.hour) == (12, 3, 0)
    assert t.tzinfo == EASTERN


def test_request_has_cookie_and_user_agent(tmp_path):
    seen = []
    fetch_input(1, year=2026, root=tmp_path, client=make_client(seen=seen), now=AFTER)
    assert len(seen) == 1
    assert seen[0].headers["cookie"] == "session=testcookie"
    assert seen[0].headers["user-agent"] == USER_AGENT
    assert str(seen[0].url) == input_url(2026, 1)


def test_existing_file_is_skipped(tmp_path):
    seen = []
    client = make_client(seen=seen)
    fetch_input(1, year=2026, root=tmp_path, client=client, now=AFTER)
    result = fetch_input(1, year=2026, root=tmp_path, client=client, now=AFTER)
    assert result is False
    assert len(seen) == 1


def test_force_downloads_again(tmp_path):
    seen = []
    client = make_client(seen=seen)
    fetch_input(1, year=2026, root=tmp_path, client=client, now=AFTER)
    result = fetch_input(
        1, year=2026, root=tmp_path, client=client, now=AFTER, force=True
    )
    assert result is True
    assert len(seen) == 2


def test_rejected_cookie_raises(tmp_path):
    with pytest.raises(FetchError, match="AOC_SESSION"):
        fetch_input(
            1, year=2026, root=tmp_path, client=make_client(status=403), now=AFTER
        )
    assert not input_file(tmp_path).exists()


def test_not_found_raises(tmp_path):
    with pytest.raises(FetchError, match="not found"):
        fetch_input(
            1, year=2026, root=tmp_path, client=make_client(status=404), now=AFTER
        )


def test_unexpected_status_raises(tmp_path):
    with pytest.raises(FetchError, match="500"):
        fetch_input(
            1, year=2026, root=tmp_path, client=make_client(status=500), now=AFTER
        )


def test_before_unlock_refuses_without_request(tmp_path):
    seen = []
    early = datetime(2026, 12, 1, 23, 59, tzinfo=EASTERN)
    with pytest.raises(FetchError, match="unlocks"):
        fetch_input(
            2, year=2026, root=tmp_path, client=make_client(seen=seen), now=early
        )
    assert seen == []
