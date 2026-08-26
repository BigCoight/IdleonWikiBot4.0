"""Tests for RANDOlist naming and drift detection.

The failure this guards against is the one that made RandoList painful in 3.0: the
game inserts a list, every later name silently points one entry to the left, and
wrong data gets published under the right label.
"""

from __future__ import annotations

import json
import shutil
from collections.abc import Iterator
from pathlib import Path

import pytest

from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.overrides import OVERRIDES_DIR, load, placeholder_names
from idleonwikibot.repos.version import Version

ROWS = [
    ["mushG", "frogG", "beanG"],
    ["jarSand", "mimicA", "crabcake"],
    ["Stiltzcho", "Builder_Bird", "Bushlyte"],
    ["unnamed", "stuff", "here"],
]

NAMES = """
[[entry]]
index = 0
name = "monsters_in_grasslands"
sample = ["mushG", "frogG", "beanG"]

[[entry]]
index = 1
name = "monsters_in_desert"
sample = ["jarSand", "mimicA", "crabcake"]

[[entry]]
index = 2
name = "npcs_in_blunder"
sample = ["Stiltzcho", "Builder_Bird", "Bushlyte"]
"""


@pytest.fixture
def fake_overrides(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[Path]:
    """Point the override loader at a temporary directory.

    The real placeholders file is copied across too: redirecting the directory
    redirects every override, not just this one.
    """
    fake = tmp_path / "overrides"
    fake.mkdir()
    (fake / "randolist.toml").write_text(NAMES, encoding="utf-8")
    shutil.copy(OVERRIDES_DIR / "placeholders.toml", fake / "placeholders.toml")
    monkeypatch.setattr("idleonwikibot.repos.overrides.OVERRIDES_DIR", fake)
    load.cache_clear()
    placeholder_names.cache_clear()
    yield fake
    load.cache_clear()
    placeholder_names.cache_clear()


def make_version(tmp_path: Path, rows: list[list[str]]) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "RANDOlist.json").write_text(json.dumps(rows), encoding="utf-8")
    return Version("1.00", tmp_path)


class TestNaming:
    def test_named_entries_are_keyed(self, tmp_path: Path, fake_overrides: Path) -> None:
        repo = RandoListRepo.load(make_version(tmp_path / "v", ROWS))
        assert repo.elements("npcs_in_blunder") == ["Stiltzcho", "Builder_Bird", "Bushlyte"]

    def test_unnamed_entries_keep_their_slot(
        self, tmp_path: Path, fake_overrides: Path
    ) -> None:
        # The game indexes into this array, so an unnamed entry must not be dropped.
        repo = RandoListRepo.load(make_version(tmp_path / "v", ROWS))
        assert len(repo.as_list) == 4
        assert repo.at(3).elements == ["unnamed", "stuff", "here"]
        assert len(repo.unnamed()) == 1

    def test_unnamed_entries_are_not_keyed(
        self, tmp_path: Path, fake_overrides: Path
    ) -> None:
        repo = RandoListRepo.load(make_version(tmp_path / "v", ROWS))
        assert len(repo.by_key) == 3

    def test_no_complaints_when_everything_lines_up(
        self, tmp_path: Path, fake_overrides: Path
    ) -> None:
        version = make_version(tmp_path / "v", ROWS)
        RandoListRepo.load(version)
        assert version.warnings == []


class TestDriftDetection:
    def test_an_inserted_list_is_caught_and_located(
        self, tmp_path: Path, fake_overrides: Path
    ) -> None:
        """The exact failure 3.0 could not see."""
        shifted = [ROWS[0], ["brand", "new", "list"], *ROWS[1:]]
        version = make_version(tmp_path / "v", shifted)
        RandoListRepo.load(version)

        joined = "\n".join(version.warnings)
        assert "monsters_in_desert" in joined
        assert "moved from index 1 to 2" in joined
        assert "npcs_in_blunder" in joined

    def test_a_removed_list_is_reported_as_missing(
        self, tmp_path: Path, fake_overrides: Path
    ) -> None:
        version = make_version(tmp_path / "v", [ROWS[0], ROWS[1]])
        RandoListRepo.load(version)
        joined = "\n".join(version.warnings)
        assert "npcs_in_blunder" in joined
        assert "not found elsewhere" in joined

    def test_edited_contents_do_not_cry_wolf(
        self, tmp_path: Path, fake_overrides: Path
    ) -> None:
        """Sixteen lists were edited in place between 2.35 and 1.19.

        An exact check would report every one of them as drift.
        """
        edited = [
            ["mushG", "frogG", "NEW_MOB", "ANOTHER"],  # two of three survive
            *ROWS[1:],
        ]
        version = make_version(tmp_path / "v", edited)
        RandoListRepo.load(version)
        assert version.warnings == []

    def test_strict_mode_raises_on_drift(
        self, tmp_path: Path, fake_overrides: Path
    ) -> None:
        shifted = [ROWS[0], ["brand", "new"], *ROWS[1:]]
        directory = tmp_path / "v" / "1.00"
        directory.mkdir(parents=True)
        (directory / "RANDOlist.json").write_text(json.dumps(shifted), encoding="utf-8")
        version = Version("1.00", tmp_path / "v", strict=True)
        with pytest.raises(ValueError, match="moved from index"):
            RandoListRepo.load(version)


class TestShippedOverride:
    """The real overrides/randolist.toml against the real extracted data."""

    def test_it_parses(self) -> None:
        entries = load("randolist")["entry"]
        assert len(entries) > 50
        assert all("index" in e and "name" in e for e in entries)

    def test_names_are_unique(self) -> None:
        names = [e["name"] for e in load("randolist")["entry"]]
        assert len(names) == len(set(names))

    def test_indices_are_unique(self) -> None:
        indices = [e["index"] for e in load("randolist")["entry"]]
        assert len(indices) == len(set(indices))

    def test_the_file_is_where_the_loader_looks(self) -> None:
        assert (OVERRIDES_DIR / "randolist.toml").is_file()
