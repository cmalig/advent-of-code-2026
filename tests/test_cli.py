import pytest

from advent_of_code_2026 import cli
from advent_of_code_2026.cli import build_parser, main
from advent_of_code_2026.client import FetchError
from advent_of_code_2026.config import ConfigError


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
