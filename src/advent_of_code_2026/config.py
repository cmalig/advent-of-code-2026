import os
from pathlib import Path


class ConfigError(Exception):
    """Raised when configuration is missing or invalid."""


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def get_year() -> int:
    default_year = 2026
    aoc_year = os.environ.get("AOC_YEAR", str(default_year))
    try:
        return int(aoc_year)
    except ValueError:
        raise ConfigError(f"AOC_YEAR must be a number, got {aoc_year!r}") from None


def day_dir(day: int, root: Path | None = None) -> Path:
    base = root if root is not None else project_root()
    return base / "days" / f"day{day:02d}"


def get_session(root: Path | None = None) -> str:
    value = os.environ.get("AOC_SESSION")
    if value:
        return value.strip()
    base = root if root is not None else project_root()
    env_file = base / ".env"
    if env_file.is_file():
        for line in env_file.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, _, val = line.partition("=")
            if key.strip() == "AOC_SESSION":
                return val.strip().strip('"').strip("'")
    raise ConfigError(
        "AOC_SESSION not found. Set it as an environment variable "
        f"or add AOC_SESSION=<cookie> to {env_file}"
    )
