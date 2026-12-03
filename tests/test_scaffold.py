import pytest

from advent_of_code_2026.scaffold import scaffold


def expected_paths(root, day):
    folder = root / "days" / f"day{day:02d}"
    return {
        "days_init": root / "days" / "__init__.py",
        "init": folder / "__init__.py",
        "solution": folder / "solution.py",
        "test": folder / "test_solution.py",
        "example": folder / "example.txt",
    }


def test_creates_all_files(tmp_path):
    created, skipped = scaffold(3, root=tmp_path, year=2026)
    paths = expected_paths(tmp_path, 3)
    assert set(created) == set(paths.values())
    assert skipped == []
    assert all(p.is_file() for p in paths.values())


def test_example_file_is_empty(tmp_path):
    scaffold(3, root=tmp_path, year=2026)
    assert expected_paths(tmp_path, 3)["example"].read_text() == ""


def test_placeholders_are_filled(tmp_path):
    scaffold(3, root=tmp_path, year=2026)
    text = expected_paths(tmp_path, 3)["solution"].read_text()
    assert "2026" in text
    assert "Day 3" in text
    assert "$" not in text


def test_existing_files_are_not_overwritten(tmp_path):
    scaffold(3, root=tmp_path, year=2026)
    solution = expected_paths(tmp_path, 3)["solution"]
    solution.write_text("# my work\n")

    created, skipped = scaffold(3, root=tmp_path, year=2026)

    assert solution.read_text() == "# my work\n"
    assert created == []
    assert solution in skipped


def test_second_day_reuses_days_package(tmp_path):
    scaffold(1, root=tmp_path, year=2026)
    created, skipped = scaffold(2, root=tmp_path, year=2026)
    paths = expected_paths(tmp_path, 2)
    assert paths["days_init"] in skipped
    assert paths["days_init"] not in created
    assert paths["solution"] in created


def test_day_numbers_are_zero_padded(tmp_path):
    scaffold(12, root=tmp_path, year=2026)
    assert (tmp_path / "days" / "day12" / "solution.py").is_file()


@pytest.mark.parametrize("key", ["solution", "test"])
def test_generated_python_is_valid(tmp_path, key):
    scaffold(3, root=tmp_path, year=2026)
    path = expected_paths(tmp_path, 3)[key]
    compile(path.read_text(), str(path), "exec")
