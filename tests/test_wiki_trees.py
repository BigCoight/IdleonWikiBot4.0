"""Tests for which tree a written page came out of, and what it is called.

The export writes more than one kind of page and they publish under different
naming schemes. What is pinned here is that the tree is *told* rather than
worked out from a path, because the rule this replaced could only ever say what
a directory was not.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.cli import main
from idleonwikibot.core.wiki import trees, upload
from idleonwikibot.core.wiki.trees import Tree

VERSION = "1.20d"


class TestWhereEachKindOfPageGoes:
    def test_each_tree_has_its_own_directory_under_one_root(self) -> None:
        version_root = Path("exported") / VERSION
        assert trees.root_of(version_root) == version_root / "wikitext"
        assert trees.folder_of(version_root, Tree.REPO).name == "repo"
        assert trees.folder_of(version_root, Tree.CHANGES).name == "changes"

    def test_no_tree_is_reserved_before_something_writes_it(self) -> None:
        # A directory that always exists and is always empty is a claim that
        # something writes it, which is the same failure as a plausible-looking
        # value standing in for a real one.
        assert [one.value for one in Tree] == ["repo", "changes"]


class TestWhatAPageIsCalled:
    """The title is the tree's to decide, not the file's."""

    def test_an_entity_page_is_its_own_title(self) -> None:
        found = trees.title_of(Tree.REPO, Path("repo/NpcRepo/Amarok.txt"), VERSION)
        assert found == "Amarok"

    def test_a_changelog_page_is_addressed_under_its_version(self) -> None:
        # The file is named after the repository and the page is not, so the
        # same stem under the other tree would upload to the wrong title.
        found = trees.title_of(
            Tree.CHANGES, Path("changes/Item/SpecificItemRepo.txt"), VERSION
        )
        assert found == "Changelog/1.20d/Items"

    def test_one_file_name_gives_two_titles_by_the_tree_it_is_in(self) -> None:
        # This is the whole reason the tree is passed: nothing about the file
        # says which scheme names it.
        path = Path("AnvilProductionRepo.txt")
        assert trees.title_of(Tree.REPO, path, VERSION) == "AnvilProductionRepo"
        assert (
            trees.title_of(Tree.CHANGES, path, VERSION) == "Changelog/1.20d/Anvil Production"
        )


class TestTheUploaderIsToldWhichTreeItWalks:
    @pytest.fixture
    def written(self, tmp_path: Path) -> Path:
        """An export with a page in each tree, and an oddly named directory."""
        pages = trees.folder_of(tmp_path / VERSION, Tree.REPO)
        (pages / "NpcRepo").mkdir(parents=True)
        (pages / "NpcRepo" / "Amarok.txt").write_text("{{npc}}", encoding="utf-8")
        # A repository whose directory begins with an underscore used to stop
        # publishing without anything saying so. It is pages, and it publishes.
        (pages / "_OddRepo").mkdir(parents=True)
        (pages / "_OddRepo" / "Blunder.txt").write_text("{{npc}}", encoding="utf-8")
        changes = trees.folder_of(tmp_path / VERSION, Tree.CHANGES)
        (changes / "Item").mkdir(parents=True)
        (changes / "Item" / "AnvilProductionRepo.txt").write_text("{{p}}", encoding="utf-8")
        return tmp_path

    def _titles(self, written: Path, monkeypatch: pytest.MonkeyPatch) -> list[str]:
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_upload.Wiki", lambda api: _NeverAsked()
        )
        monkeypatch.setattr(
            "idleonwikibot.core.cli.wiki_upload.sections_for",
            lambda archive, version, root: (written, _Resolved()),
        )
        main(
            [
                "wiki-upload",
                "--api",
                "https://example.invalid/api.php",
                "--exported-root",
                str(written),
            ]
        )
        manifest = json.loads(
            (
            trees.folder_of(written / VERSION, trees.Tree.REPO)
            / upload.MANIFEST
        ).read_text(
                encoding="utf-8"
            )
        )
        return sorted(manifest["pages"])

    def test_only_the_tree_it_was_given_is_uploaded(
        self, written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The changelog page sits beside the entity pages and is not sent: the
        # uploader walks `repo/` because it was told to, not because it
        # recognised a name.
        assert self._titles(written, monkeypatch) == ["Amarok", "Blunder"]

    def test_a_directory_named_with_an_underscore_now_publishes(
        self, written: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The rule that skipped these could only say what a directory was not,
        # and a repository whose name began with an underscore would have gone
        # quiet with nothing reporting it.
        assert "Blunder" in self._titles(written, monkeypatch)


class _Resolved:
    """Stands in for the archive's answer about which build is being read."""

    label = VERSION

    def report(self) -> None:
        return None


class _NeverAsked:
    """Stands in for the wiki. A dry run must not read or write through it."""

    def read(self, title: str) -> str | None:
        return None

    def edit(self, title: str, text: str, summary: str) -> None:
        raise AssertionError(f"a dry run wrote {title}")
