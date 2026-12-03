from importlib.resources import files
from pathlib import Path
from string import Template

from .config import day_dir, get_year, project_root


def render(name: str, **values) -> str:
    text = (files("advent_of_code_2026") / "templates" / name).read_text()
    return Template(text).substitute(**values)


def scaffold(day: int, root: Path | None = None, year: int | None = None):
    """Create days/dayNN. Returns (created, skipped) lists of paths."""
    base = root if root is not None else project_root()
    year = year if year is not None else get_year()
    folder = day_dir(day, base)

    contents = {
        base / "days" / "__init__.py": "",
        folder / "__init__.py": "",
        folder / "solution.py": render("solution.py.tmpl", year=year, day=day),
        folder / "test_solution.py": render(
            "test_solution.py.tmpl", year=year, day=day
        ),
        folder / "example.txt": "",
    }

    created, skipped = [], []
    for path, text in contents.items():
        if path.exists():
            skipped.append(path)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        created.append(path)
    return created, skipped
