"""Tests for the file whose name says which build a capture holds.

A capture's directory is its hash, because the hash identifies a build and the
label is an annotation (decisions 27 and 88). That makes renaming free and the
archive unbrowsable, and the sweep is turning one hash-named directory into a
hundred and fifty. The signpost buys the browsing back for a few hundred bytes.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.store import signpost
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.versions import VersionLabel

GID = "7317111908606784190"


def entry(sha: str = "39" * 32, directory: str = "399de2ced67d") -> VersionEntry:
    return VersionEntry(
        sha256=sha,
        captured="2026-08-28 12:24:04",
        directory=directory,
        label="1.20",
        manifest=GID,
        stated="1.20",
    )


class TestTheNameIsThePoint:
    def test_the_file_is_named_after_the_label(self, tmp_path: Path) -> None:
        # A directory listing has to answer the question without anything being
        # opened. That is the whole feature.
        signpost.write(tmp_path, entry(), "1.20")
        assert [one.name for one in tmp_path.glob("*.md")] == ["1.20.md"]

    def test_renaming_replaces_it_rather_than_accumulating(
        self, tmp_path: Path
    ) -> None:
        # Two signposts in one directory would be two answers to a question
        # that has one.
        signpost.write(tmp_path, entry(), "1.20")
        signpost.write(tmp_path, entry(), "1.20a")
        assert [one.name for one in tmp_path.glob("*.md")] == ["1.20a.md"]

    def test_a_capture_with_no_name_keeps_no_signpost(self, tmp_path: Path) -> None:
        # A swept build is captured under its hash and named later; until then
        # the hash is the only honest answer and the directory says so already.
        signpost.write(tmp_path, entry(), "1.20")
        signpost.clear(tmp_path)
        assert list(tmp_path.glob("*.md")) == []

    def test_a_directory_that_is_not_there_is_not_written_into(
        self, tmp_path: Path
    ) -> None:
        assert signpost.write(tmp_path / "gone", entry(), "1.20") is None


class TestWhatItSays:
    def test_it_carries_the_way_back_to_the_bytes(self, tmp_path: Path) -> None:
        # The reason it has a body at all. If the archive goes the way it went
        # on 2026-08-28, the manifest id is what restores this build -- and it
        # should be readable from inside the thing it would restore.
        path = signpost.write(tmp_path, entry(), "1.20")
        assert path is not None
        text = path.read_text(encoding="utf-8")
        assert f"recover --run --manifest {GID}" in text

    def test_a_capture_with_no_manifest_offers_no_command(
        self, tmp_path: Path
    ) -> None:
        # There is no way back for it, and printing a command that cannot work
        # would be worse than printing none.
        nameless = VersionEntry(
            sha256="44" * 32,
            captured="2026-08-28 12:24:04",
            directory="44e982ebabc3",
            label="1.18",
        )
        path = signpost.write(tmp_path, nameless, "1.18")
        assert path is not None
        assert "recover --run" not in path.read_text(encoding="utf-8")

    def test_it_says_which_directory_it_is_in(self, tmp_path: Path) -> None:
        path = signpost.write(tmp_path, entry(), "1.20")
        assert path is not None
        assert "399de2ced67d" in path.read_text(encoding="utf-8")


class TestTheArchiveKeepsItCurrent:
    def test_naming_a_capture_puts_one_there(self, tmp_path: Path) -> None:
        archive = Archive(tmp_path)
        (tmp_path / "399de2ced67d").mkdir(parents=True)
        archive.record(entry())
        assert (tmp_path / "399de2ced67d" / "1.20.md").is_file()

    def test_relabelling_renames_it_and_moves_nothing_else(
        self, tmp_path: Path
    ) -> None:
        # Decision 88's property, checked rather than assumed: the artefacts do
        # not move when a build is renamed. Only this file does.
        archive = Archive(tmp_path)
        directory = tmp_path / "399de2ced67d"
        directory.mkdir(parents=True)
        (directory / "data.json").write_text("{}", encoding="utf-8")
        archive.record(entry())
        archive.relabel("1.20", "1.20a")
        assert (directory / "1.20a.md").is_file()
        assert not (directory / "1.20.md").exists()
        assert (directory / "data.json").read_text(encoding="utf-8") == "{}"

    def test_an_unnamed_capture_is_left_without_one(self, tmp_path: Path) -> None:
        archive = Archive(tmp_path)
        directory = tmp_path / "399de2ced67d"
        directory.mkdir(parents=True)
        archive.register(entry())
        archive.versions.record(VersionLabel("39" * 32, "1.20", None, GID))
        archive.versions.forget("39" * 32)
        assert archive.signpost("39" * 32) is None
        assert list(directory.glob("*.md")) == []
