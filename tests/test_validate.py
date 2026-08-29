"""Tests for the 3.0 comparison."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.export.validate import compare_repo, render


def write(root: Path, kind: str, category: str, name: str, payload: object) -> None:
    path = root / kind / category / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")


@pytest.fixture
def pair(tmp_path: Path) -> tuple[Path, Path]:
    return tmp_path / "old", tmp_path / "new"


ROWS = [{"name": "A", "cost": 1}, {"name": "B", "cost": 2}]
KEYED = {"A": {"name": "A", "cost": 1}, "B": {"name": "B", "cost": 2}}


class TestClean:
    def test_identical_exports_compare_clean(self, pair: tuple[Path, Path]) -> None:
        old, new = pair
        for root in (old, new):
            write(root, "repo", "Test", "R", KEYED)
            write(root, "list", "Test", "R", ROWS)
        result = compare_repo("R", "Test", old, new)
        assert result.is_clean
        assert result.status == "ok"


class TestDifferences:
    def test_a_row_count_change_is_caught(self, pair: tuple[Path, Path]) -> None:
        old, new = pair
        write(old, "repo", "Test", "R", KEYED)
        write(old, "list", "Test", "R", ROWS)
        write(new, "repo", "Test", "R", KEYED)
        write(new, "list", "Test", "R", ROWS[:1])
        result = compare_repo("R", "Test", old, new)
        assert not result.is_clean
        assert "ROW COUNT" in render([result])

    def test_a_missing_key_is_named(self, pair: tuple[Path, Path]) -> None:
        old, new = pair
        write(old, "repo", "Test", "R", KEYED)
        write(new, "repo", "Test", "R", {"A": KEYED["A"]})
        result = compare_repo("R", "Test", old, new)
        assert result.missing_keys == ["B"]

    def test_a_changed_value_is_reported_with_both_sides(
        self, pair: tuple[Path, Path]
    ) -> None:
        old, new = pair
        write(old, "repo", "Test", "R", KEYED)
        write(new, "repo", "Test", "R", {**KEYED, "A": {"name": "A", "cost": 99}})
        result = compare_repo("R", "Test", old, new)
        assert result.value_diffs == ["A.cost: 1 -> 99"]

    def test_renamed_fields_are_reported_separately_from_values(
        self, pair: tuple[Path, Path]
    ) -> None:
        old, new = pair
        write(old, "repo", "Test", "R", {"A": {"name": "A", "maxLvl": 5}})
        write(new, "repo", "Test", "R", {"A": {"name": "A", "maxLevel": 5}})
        result = compare_repo("R", "Test", old, new)
        assert result.only_old_fields == ["maxLvl"]
        assert result.only_new_fields == ["maxLevel"]
        assert result.value_diffs == []


class TestNumericSpelling:
    def test_int_and_float_spellings_agree(self, pair: tuple[Path, Path]) -> None:
        # 3.0 wrote some numbers as strings and some integers as floats.
        old, new = pair
        write(old, "repo", "Test", "R", {"A": {"cost": "5"}})
        write(new, "repo", "Test", "R", {"A": {"cost": 5}})
        assert compare_repo("R", "Test", old, new).value_diffs == []

    def test_genuinely_different_numbers_still_differ(
        self, pair: tuple[Path, Path]
    ) -> None:
        old, new = pair
        write(old, "repo", "Test", "R", {"A": {"cost": "5"}})
        write(new, "repo", "Test", "R", {"A": {"cost": 6}})
        assert compare_repo("R", "Test", old, new).value_diffs


class TestMissingSides:
    def test_no_reference_is_not_a_failure(self, pair: tuple[Path, Path]) -> None:
        old, new = pair
        write(new, "repo", "Test", "R", KEYED)
        result = compare_repo("R", "Test", old, new)
        assert result.status == "no reference"

    def test_missing_output_is_a_failure(self, pair: tuple[Path, Path]) -> None:
        old, new = pair
        write(old, "repo", "Test", "R", KEYED)
        result = compare_repo("R", "Test", old, new)
        assert result.status == "missing"
