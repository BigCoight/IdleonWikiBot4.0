"""A run reports the state it is in, and a test says what it does not have.

Two faults with one shape: something claims a state it is not in and is believed.

`update` **wrote everything correctly and then crashed listing it.** It took the
first page's parent for the tree's root, and a changelog page is filed
`<Category>/<Repo>.txt` -- so page one gave `changes/Arcade` and page two raised
against it. It needs a patch spanning two categories to show at all. 1.21 spanned
eight and wrote 24 pages, every one of them correct.

And a test decided a build was present with `is_dir()`, so **a half-extracted
directory passed**. The tests then ran against data that is not there and failed
as though the data were wrong -- the opposite of what Task A77's skip is for.

Both survived because no test had either shape.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import builds_held
import conftest
import pytest

from idleonwikibot.core.cli import update as command
from idleonwikibot.core.extract.runner import MANIFEST

#: A patch of 1.21's own shape: 24 changelog pages across 8 categories, which is
#: the shape that broke. Written out rather than counted so the categories are
#: visible -- with one category the fault does not reproduce at all.
#:
#: `Worlds` nests a world number under it, so a page is two levels down as well
#: as one. That is 1.21's own tree, and a root worked out from a path has to be
#: right about both depths.
PATCH = {
    "Arcade": ["ArcadeBonusRepo"],
    "Cards": ["CardRepo"],
    "Dungeon": ["DungeonPassiveRepo"],
    "Item": ["TrappingCritterRepo", "DetDropsRepo", "ItemRepo", "ItemSourceRepo", "ItemUsageRepo"],
    "Misc": [
        "AssetRepo",
        "CompanionRepo",
        "DeathNoteMonsterRepo",
        "TaskRepo",
        "TaskShopUpgradeRepo",
        "TomeLineRepo",
        "VaultUpgradeRepo",
    ],
    "Npc": ["MainQuestRepo", "NpcRepo", "QuestNameRepo"],
    "Talents": ["TalentRepo", "TalentTreeRepo"],
    "Worlds": [
        "7/ArmoryUpgradeRepo",
        "7/ResearchGridBonusRepo",
        "7/SushiStationUpgradeRepo",
        "7/SpelunkingUpgradeRepo",
    ],
}


def patch_pages(root: Path) -> list[Path]:
    return [
        root / category / f"{repo}.txt"
        for category, repos in PATCH.items()
        for repo in repos
    ]


class TestAPatchSpanningCategoriesReportsItsPages:
    def test_all_of_them_are_named_under_the_root(self, tmp_path: Path) -> None:
        root = tmp_path / "1.21" / "wikitext" / "changes"
        pages = patch_pages(root)
        assert len(pages) == 24
        assert len(PATCH) == 8

        lines = command.page_lines(root, pages)

        assert lines[0] == f"24 wiki changelog page(s) -> {root}"
        assert len(lines) == 25
        # Every one of them named under the tree, and none of them absolute --
        # which is what fails the moment the root is one page's category.
        assert all(not line[2:].startswith(("/", "C:")) for line in lines[1:])
        assert "  Arcade/ArcadeBonusRepo.txt" in lines
        assert "  Worlds/7/ArmoryUpgradeRepo.txt" in lines
        assert "  Npc/QuestNameRepo.txt" in lines

    def test_the_first_pages_parent_is_not_the_root(self, tmp_path: Path) -> None:
        # The bug itself, stated as what must not happen: page one's parent is
        # `changes/Arcade`, and every page in the other seven categories is
        # outside it.
        root = tmp_path / "changes"
        pages = patch_pages(root)
        assert pages[0].parent == root / "Arcade"
        outside = [page for page in pages if root / "Arcade" not in page.parents]
        assert len(outside) == 23

    def test_a_page_outside_the_root_is_printed_rather_than_raised_on(
        self, tmp_path: Path
    ) -> None:
        # The listing is the last thing a finished run does. Whatever is odd
        # about a path, saying it is better than losing the run's report.
        root = tmp_path / "changes"
        stray = tmp_path / "elsewhere" / "Odd.txt"
        assert command.page_lines(root, [stray])[1] == f"  {stray.as_posix()}"

    def test_no_pages_is_no_lines(self, tmp_path: Path) -> None:
        assert command.page_lines(tmp_path, []) == []


class TestAReportingFailureIsNotSuccess:
    """The capture is written; only the report failed. Both halves of that
    sentence have to reach the exit code, because 0 sends a person away happy
    and an ordinary failure sends them to re-run a run that is already done."""

    def test_it_does_not_exit_zero(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr(command, "run_update", lambda **_: object())
        monkeypatch.setattr(
            command, "report", _raising("'a/b' is not in the subpath of 'a/c'")
        )
        code = command.run(_args(tmp_path))
        assert code == command.REPORT_FAILED
        assert code != 0

    def test_it_says_the_capture_is_written(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr(command, "run_update", lambda **_: object())
        monkeypatch.setattr(command, "report", _raising("no root"))
        command.run(_args(tmp_path))
        said = capsys.readouterr().err
        assert "the capture is written" in said
        assert "no root" in said


def _raising(message: str) -> object:
    def raise_it(*_: object, **__: object) -> int:
        raise ValueError(message)

    return raise_it


def _args(tmp_path: Path) -> argparse.Namespace:
    return argparse.Namespace(
        archive_root=tmp_path / "archive",
        version=None,
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
        bundle=None,
        game_dir=None,
        pak=None,
        force=False,
        at_the_time=False,
        redo=None,
        wiki_reads=False,
        strict=False,
        workers=1,
        no_cache=True,
    )


def extracted_build(root: Path, label: str, *, whole: bool) -> Path:
    """A build directory, complete or interrupted part way through extraction.

    The manifest is what `extract` writes **after every pass**, so a directory
    holding one has been through the whole pipeline. Half-extracted here is the
    real shape: the manifest is there and some of the files it names are not,
    which is what a run interrupted during the swap leaves.
    """
    directory = root / label
    directory.mkdir(parents=True)
    names = ["AFKdescriptions", "CardRepo", "ItemToCraft", "TalentDescriptions"]
    for name in names if whole else names[:1]:
        (directory / f"{name}.json").write_text("[]", encoding="utf-8")
    (directory / MANIFEST).write_text(
        json.dumps(
            {
                "extracted_as": label,
                "sections": [
                    {"name": name, "status": "extracted"} for name in names
                ]
                # An empty section has no file by design. Expecting one would
                # report every complete build as half a build.
                + [{"name": "NothingHere", "status": "empty"}],
            }
        ),
        encoding="utf-8",
    )
    return directory


class TestAHalfExtractedBuildSkipsRatherThanFails:
    def test_a_directory_with_no_manifest_is_not_extracted(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The `is_dir()` check passed this, and every test naming the build then
        # ran against missing data.
        (tmp_path / "1.21").mkdir(parents=True)
        monkeypatch.setattr(conftest, "SECTIONS_ROOT", tmp_path)
        with pytest.raises(BaseException, match="is not extracted in this checkout"):
            conftest.extracted.__wrapped__()("1.21")  # type: ignore[attr-defined]

    def test_a_build_missing_what_its_manifest_names_says_what(
        self, tmp_path: Path
    ) -> None:
        directory = extracted_build(tmp_path, "1.21", whole=False)
        assert builds_held.missing_sections(directory) == (
            "CardRepo",
            "ItemToCraft",
            "TalentDescriptions",
        )

    def test_a_complete_build_is_missing_nothing(self, tmp_path: Path) -> None:
        directory = extracted_build(tmp_path, "1.21", whole=True)
        assert builds_held.missing_sections(directory) == ()

    def test_the_skip_names_the_build_and_what_was_missing(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        extracted_build(tmp_path, "1.21", whole=False)
        monkeypatch.setattr(conftest, "SECTIONS_ROOT", tmp_path)
        with pytest.raises(BaseException, match="1.21 is half-extracted") as raised:
            conftest.extracted.__wrapped__()("1.21")  # type: ignore[attr-defined]
        assert "CardRepo" in str(raised.value)
