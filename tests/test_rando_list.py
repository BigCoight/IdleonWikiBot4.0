"""Tests for RANDOlist naming and drift detection.

The failure this guards against: the game inserts a list, every later name
silently points one entry to the left, and wrong data gets published under the
right label.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from pathlib import Path

import pytest
from conftest import fake_overrides as build_overrides

from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.overrides import load, path_of
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.plumbing.game_lists.rando_listo2_repo import RandoListo2Repo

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
    fake = build_overrides(
        tmp_path, copy=("placeholders",), write={"randolist": NAMES}
    )
    monkeypatch.setattr("idleonwikibot.repos._core.overrides.loader.OVERRIDES_DIR", fake)
    overrides.forget_everything_read()
    yield fake
    overrides.forget_everything_read()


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
        """The exact failure a positional name list cannot see."""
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
    """The real overrides/tables/randolist.toml against the real extracted data."""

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
        assert path_of("randolist").is_file()


# ----------------------------------------------------------------------
# The second section


O2_NAMES = """
[[entry]]
index = 1
name = "gaming_import_names"
sample = ["Little_Sprinkler", "Dirty_Shovel"]
"""

O2_ROWS = [
    ["a", "b"],
    ["Little_Sprinkler", "Dirty_Shovel", "Autumn_Squirrel"],
    ["unnamed", "here"],
]


@pytest.fixture
def two_sections(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    """Both sections' name files, so neither can be read through the other's."""
    fake = build_overrides(
        tmp_path,
        copy=("placeholders",),
        write={"randolist": NAMES, "randolisto2": O2_NAMES},
    )
    monkeypatch.setattr("idleonwikibot.repos._core.overrides.loader.OVERRIDES_DIR", fake)
    overrides.forget_everything_read()
    yield fake
    overrides.forget_everything_read()


def make_both(tmp_path: Path) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "RANDOlist.json").write_text(json.dumps(ROWS), encoding="utf-8")
    (directory / "RandoListo2.json").write_text(json.dumps(O2_ROWS), encoding="utf-8")
    return Version("1.00", tmp_path)


class TestTheSecondSection:
    def test_it_reads_its_own_names_not_the_first_section_s(
        self, tmp_path: Path, two_sections: Path
    ) -> None:
        # Both sections index from 0 and neither index means anything to the
        # other. One name file each is what stops `RANDOlist[1]`'s name --
        # `monsters_in_desert` -- landing on `RandoListo2[1]`, which is a list
        # of garden imports and would be published under a monster's label.
        repo = RandoListo2Repo.load(make_both(tmp_path / "v"))
        assert repo.elements("gaming_import_names")[0] == "Little_Sprinkler"
        assert "monsters_in_desert" not in repo.by_key

    def test_the_first_section_is_unaffected_by_the_second(
        self, tmp_path: Path, two_sections: Path
    ) -> None:
        repo = RandoListRepo.load(make_both(tmp_path / "v"))
        assert "gaming_import_names" not in repo.by_key
        assert repo.elements("monsters_in_desert") == ["jarSand", "mimicA", "crabcake"]

    def test_a_moved_entry_is_reported_against_its_own_file(
        self, tmp_path: Path, two_sections: Path
    ) -> None:
        # The whole point of carrying a sample. The message has to name the file
        # a person would edit, and for this section that is not `randolist`.
        shifted = [["pushed", "in", "front"], *O2_ROWS]
        directory = tmp_path / "v/1.00"
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "RANDOlist.json").write_text(json.dumps(ROWS), encoding="utf-8")
        (directory / "RandoListo2.json").write_text(json.dumps(shifted), encoding="utf-8")
        version = Version("1.00", tmp_path / "v")
        RandoListo2Repo.load(version)
        assert any(
            "randolisto2.toml" in w and "RandoListo2" in w for w in version.warnings
        ), version.warnings

    def test_three_entries_of_it_are_read_by_the_games_own_logic(self) -> None:
        # Rows 8, 13 and 14, which is why the other twelve are named from their
        # contents: no reader exists to name them after. The pattern has to allow
        # the annotated form -- a read already carrying a name renders as
        # `RandoListo2[8 = BonusAmountcook]`, and a pattern ending at the digits
        # reports the section as read by nothing at all.
        #
        # Row 8 alone was the whole list while the extractor read only the direct
        # children of a dispatch function's body. 13 and 14 are read by
        # `Holes2.Cglunko_upgBon` and `Holes2.Cglunko_upgCost`, two branches of a
        # minified ternary chain -- so **a row having no reader is a claim about
        # the extractor as much as about the game**, and is only worth acting on
        # while this passes.
        rules = Path("generated/exported/1.20d/logic/_rules.json")
        if not rules.is_file():
            pytest.skip("this version's deciphered logic is not extracted here")
        text = rules.read_text(encoding="utf-8")
        read = re.findall(r"RandoListo2\[(\d+)(?:[ =?][^\]]*)?\]", text)
        assert sorted({int(i) for i in read}) == [8, 13, 14]
