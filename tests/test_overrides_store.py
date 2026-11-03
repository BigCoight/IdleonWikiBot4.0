"""The shape of `overrides/`: six folders, two of them split into files."""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest

from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.overrides.loader import folders_under


def test_a_stem_s_folder_is_the_one_its_file_is_in(tmp_path: Path) -> None:
    (tmp_path / "wiki").mkdir()
    (tmp_path / "tables").mkdir()
    (tmp_path / "wiki" / "world_titles.toml").write_text("", encoding="utf-8")
    (tmp_path / "tables" / "section_indexes").mkdir()
    assert folders_under(tmp_path) == {"world_titles": "wiki", "section_indexes": "tables"}


def test_a_stem_two_folders_hold_is_refused(tmp_path: Path) -> None:
    for folder in ("names", "tables"):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "glyphs.toml").write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="glyphs"):
        folders_under(tmp_path)


def test_a_stem_nobody_declared_is_refused_rather_than_searched_for() -> None:
    # Falling back to a search would let a file land in any of the six folders
    # and still load, which throws away the only thing the folders say: whether
    # an entry there needs evidence.
    with pytest.raises(KeyError):
        overrides.load("no_such_override")


@pytest.mark.parametrize("stem", sorted(overrides.FOLDER_OF))
def test_each_file_says_whether_code_writes_it(stem: str) -> None:
    # A person edits these by hand, and what they need to know before typing is
    # whether a regeneration will take it away again. `versions.toml` claimed
    # for a fortnight to be the only written file, which made regenerating
    # `section_indexes` wholesale look safe. It was not.
    path = overrides.path_of(stem)
    files = sorted(path.glob("*.toml")) if path.is_dir() else [path]
    for one in files:
        assert "WRITTEN BY CODE:" in one.read_text(encoding="utf-8"), one


@pytest.mark.parametrize("stem", sorted(overrides.SPLIT_STEMS))
def test_a_split_stem_reads_back_as_one_list(stem: str) -> None:
    directory = overrides.path_of(stem)
    assert directory.is_dir()
    parts = sorted(directory.glob("*.toml"))
    assert len(parts) > 1
    counted = 0
    for part in parts:
        with part.open("rb") as handle:
            counted += len(tomllib.load(handle).get("entry", []))
    assert len(overrides.load(stem)["entry"]) == counted


def test_a_split_files_entries_all_belong_to_it() -> None:
    # The filename is the key. A `Holes` entry in `Spelunk.toml` would load
    # perfectly and be impossible to find, and a regeneration writing `Holes`
    # would then leave a second copy behind in the file it did not touch.
    for path in sorted(overrides.path_of("save_indexes").glob("*.toml")):
        with path.open("rb") as handle:
            entries = tomllib.load(handle).get("entry", [])
        assert entries
        assert {str(e["container"]) for e in entries} == {path.stem}
    for path in sorted(overrides.path_of("section_indexes").glob("*.toml")):
        with path.open("rb") as handle:
            entries = tomllib.load(handle).get("entry", [])
        assert entries
        assert {str(e["section"]) for e in entries} == {path.stem}


def test_a_split_stem_refuses_two_files_claiming_one_scalar(tmp_path: Path) -> None:
    # Lists join; anything else cannot, and picking a winner by sort order would
    # hide the day two files disagree about the same setting.
    directory = tmp_path / "overrides" / "names" / "save_indexes"
    directory.mkdir(parents=True)
    (directory / "a.toml").write_text('note = "one"\n', encoding="utf-8")
    (directory / "b.toml").write_text('note = "two"\n', encoding="utf-8")
    original = overrides.loader.OVERRIDES_DIR
    overrides.loader.OVERRIDES_DIR = tmp_path / "overrides"
    overrides.forget_everything_read()
    try:
        with pytest.raises(ValueError, match="neither wins"):
            overrides.load("save_indexes")
    finally:
        overrides.loader.OVERRIDES_DIR = original
        overrides.forget_everything_read()


def test_the_folders_are_the_six_that_were_agreed() -> None:
    # The split that carries information is `names/` against `layout/`: one
    # needs evidence and the other cannot have any. Adding a seventh folder is a
    # decision about what kinds of claim this project makes, not a tidy-up.
    #
    # `wiki/` is the sixth, and the one whose claim is not about the game at
    # all: how the wiki writes something we already hold, wrong only on a
    # published page, evidenced by what the wiki's own templates do.
    assert set(overrides.FOLDER_OF.values()) == {
        "names",
        "tables",
        "sprites",
        "layout",
        "archive",
        "wiki",
    }
