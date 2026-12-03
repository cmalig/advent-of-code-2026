import pytest

from advent_of_code_2026.config import (
    ConfigError,
    day_dir,
    get_session,
    get_year,
    project_root,
)


def test_day_dir_pads_single_digit(tmp_path):
    assert day_dir(3, tmp_path) == tmp_path / "days" / "day03"


def test_day_dir_two_digits(tmp_path):
    assert day_dir(12, tmp_path) == tmp_path / "days" / "day12"


def test_day_dir_defaults_to_project_root():
    assert day_dir(1) == project_root() / "days" / "day01"


def test_session_from_env(monkeypatch, tmp_path):
    monkeypatch.setenv("AOC_SESSION", "fromenv")
    assert get_session(tmp_path) == "fromenv"


def test_session_from_dotenv(monkeypatch, tmp_path):
    monkeypatch.delenv("AOC_SESSION", raising=False)
    (tmp_path / ".env").write_text('# comment\n\nAOC_SESSION="abc=123"\n')
    assert get_session(tmp_path) == "abc=123"


def test_env_var_beats_dotenv(monkeypatch, tmp_path):
    monkeypatch.setenv("AOC_SESSION", "fromenv")
    (tmp_path / ".env").write_text("AOC_SESSION=fromfile\n")
    assert get_session(tmp_path) == "fromenv"


def test_missing_session_raises(monkeypatch, tmp_path):
    monkeypatch.delenv("AOC_SESSION", raising=False)
    with pytest.raises(ConfigError):
        get_session(tmp_path)


def test_year_defaults_to_2026(monkeypatch):
    monkeypatch.delenv("AOC_YEAR", raising=False)
    assert get_year() == 2026


def test_year_from_env(monkeypatch):
    monkeypatch.setenv("AOC_YEAR", "2027")
    assert get_year() == 2027


def test_year_not_a_number_raises(monkeypatch):
    monkeypatch.setenv("AOC_YEAR", "abc")
    with pytest.raises(ConfigError, match="AOC_YEAR"):
        get_year()
