import pytest

from advent_of_code_2026 import cli
from advent_of_code_2026.cli import build_parser, main
from advent_of_code_2026.client import FetchError
from advent_of_code_2026.config import ConfigError, project_root


def test_new_parses_day():
    args = build_parser().parse_args(["new", "3"])
    assert args.command == "new"
    assert args.day == 3


@pytest.mark.parametrize("bad", ["0", "26", "-1", "abc"])
def test_invalid_day_rejected(bad):
    with pytest.raises(SystemExit):
        build_parser().parse_args(["fetch", bad])


def test_subcommand_required():
    with pytest.raises(SystemExit):
        build_parser().parse_args([])


def test_fetch_force_defaults_to_false():
    assert build_parser().parse_args(["fetch", "3"]).force is False


def test_fetch_force_flag():
    assert build_parser().parse_args(["fetch", "3", "--force"]).force is True


def test_error_message_for_invalid_day(capsys):
    with pytest.raises(SystemExit):
        main(["fetch", "26"])
    assert "between 1 and 25" in capsys.readouterr().err


def test_fetch_downloaded(monkeypatch, capsys):
    calls = []

    def fake_fetch(day, force):
        calls.append((day, force))
        return True

    monkeypatch.setattr(cli, "fetch_input", fake_fetch)
    main(["fetch", "3", "--force"])
    assert calls == [(3, True)]
    assert "Downloaded input for day 3" in capsys.readouterr().out


def test_fetch_already_downloaded(monkeypatch, capsys):
    monkeypatch.setattr(cli, "fetch_input", lambda day, force: False)
    main(["fetch", "3"])
    assert "Already downloaded" in capsys.readouterr().out


@pytest.mark.parametrize("error", [FetchError("nope"), ConfigError("nope")])
def test_fetch_error_exits_1(monkeypatch, capsys, error):
    def boom(day, force):
        raise error

    monkeypatch.setattr(cli, "fetch_input", boom)
    with pytest.raises(SystemExit) as exc:
        main(["fetch", "3"])
    assert exc.value.code == 1
    assert "nope" in capsys.readouterr().err


def fake_scaffold_factory(calls):
    def fake(day):
        calls.append(day)
        folder = project_root() / "days" / f"day{day:02d}"
        return [folder / "solution.py"], [folder / "example.txt"]

    return fake


def test_new_no_fetch_flag_parses():
    assert build_parser().parse_args(["new", "3"]).no_fetch is False
    assert build_parser().parse_args(["new", "3", "--no-fetch"]).no_fetch is True


def test_new_scaffolds_then_fetches(monkeypatch, capsys):
    scaffolded, fetched = [], []
    monkeypatch.setattr(cli, "scaffold", fake_scaffold_factory(scaffolded))
    monkeypatch.setattr(
        cli, "fetch_input", lambda day, force: fetched.append(day) or True
    )
    main(["new", "3"])
    assert scaffolded == [3]
    assert fetched == [3]
    out = capsys.readouterr().out
    assert "created  days/day03/solution.py" in out
    assert "skipped  days/day03/example.txt (already exists)" in out


def test_new_no_fetch_skips_download(monkeypatch):
    fetched = []
    monkeypatch.setattr(cli, "scaffold", fake_scaffold_factory([]))
    monkeypatch.setattr(
        cli, "fetch_input", lambda day, force: fetched.append(day) or True
    )
    main(["new", "3", "--no-fetch"])
    assert fetched == []


def test_new_fetch_failure_keeps_scaffold(monkeypatch, capsys):
    scaffolded = []
    monkeypatch.setattr(cli, "scaffold", fake_scaffold_factory(scaffolded))

    def boom(day, force):
        raise FetchError("not unlocked")

    monkeypatch.setattr(cli, "fetch_input", boom)
    with pytest.raises(SystemExit) as exc:
        main(["new", "3"])
    assert exc.value.code == 1
    assert scaffolded == [3]
    captured = capsys.readouterr()
    assert "created" in captured.out
    assert "not unlocked" in captured.err


def test_new_config_error_exits_1(monkeypatch, capsys):
    def bad_scaffold(day):
        raise ConfigError("bad year")

    monkeypatch.setattr(cli, "scaffold", bad_scaffold)
    with pytest.raises(SystemExit) as exc:
        main(["new", "3"])
    assert exc.value.code == 1
    assert "bad year" in capsys.readouterr().err
