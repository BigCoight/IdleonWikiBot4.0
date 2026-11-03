"""The roots, pinned -- a root that resolves somewhere plausible and wrong is the
quiet failure this project refuses.

Every one of these is derived from ``__file__``, so none of them raises when it is
wrong. `generated/exported` instead of `exported` writes a whole export into a
directory nobody looks in and reports success; `archive/` off by one level makes
the one directory with no second copy invisible. The mistake is silent, which is
why it is asserted rather than looked at.
"""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import cast

import pytest

from idleonwikibot import paths
from idleonwikibot.core.cli import build_parser


def test_the_package_root_is_the_package() -> None:
    assert (paths.PACKAGE_ROOT / "__init__.py").is_file()
    assert paths.PACKAGE_ROOT.name == "idleonwikibot"


def test_the_repository_root_is_one_level_above_the_package() -> None:
    # The two differ by exactly one level, and at a call site that difference is
    # invisible. Naming both is the only thing that makes it visible.
    assert paths.PACKAGE_ROOT.parent == paths.REPO_ROOT
    assert (paths.REPO_ROOT / "pyproject.toml").is_file()
    assert (paths.REPO_ROOT / "pytest.ini").is_file()


def test_the_committed_directories_are_where_they_are_said_to_be() -> None:
    assert (paths.OVERRIDES_DIR / "archive" / "versions.toml").is_file()
    assert paths.DOCS_ROOT.is_dir()
    assert paths.CHANGES_ROOT.is_dir()
    assert (paths.TEMPLATES_ROOT / "base.html").is_file()
    assert (paths.REPORTS_ROOT / "README.md").is_file()


def test_the_overrides_are_inside_the_package() -> None:
    # Being hand-edited is an argument for the root, and it loses to these
    # being data the package needs in order to run -- like `templates/`,
    # which the test below pins for the same reason. Asserting existence alone
    # would not have caught the move: the files exist either way.
    assert paths.OVERRIDES_DIR.parent == paths.PACKAGE_ROOT


def test_the_release_fragments_live_with_the_task_material() -> None:
    # It moved out of the root with the changelog, and to the opposite place,
    # because they are opposite things: `update` writes a changelog page, so that
    # is output; a task worker writes a release fragment, so that is task
    # material. Asserting existence alone would not have caught either move.
    assert paths.CHANGES_ROOT.parent == paths.REPO_ROOT / ".claude"


def test_the_changelog_page_is_written_beside_that_builds_other_output(
    tmp_path: Path,
) -> None:
    """Where the patch notes go.

    They are output like everything else ``update`` writes, so they
    are neither committed nor given a directory of their own; each page sits with
    the ``repo/``, ``list/``, ``ts/`` and ``logic/`` of the same build.

    Taking the export root rather than a changelog root is what makes that true
    by construction -- with two roots the page can be written somewhere the
    export is not, and a report nobody finds accumulates nothing.
    """
    from idleonwikibot.core.diff.changelog.pages import PatchPages
    from idleonwikibot.core.store.report import Changelog, write_markdown

    # A stand-in rather than a real Changelog: `write_markdown` reads the new
    # label, calls `markdown()` and asks for its pages, and building a real one
    # needs two archive entries, which would make this a test of the archive.
    class _Page:
        new = SimpleNamespace(label="1.21")

        def markdown(self) -> str:
            return "# 1.21" + chr(10)

        def pages(self) -> PatchPages:
            return PatchPages(old_version="1.20", new_version="1.21")

    page = write_markdown(cast(Changelog, _Page()), tmp_path)
    assert page == tmp_path / "1.21" / "changelog.md"
    assert page.read_text(encoding="utf-8")


def test_update_has_no_changelog_root_of_its_own() -> None:
    # The second half of the same point: one root, so the two cannot disagree.
    with pytest.raises(SystemExit):
        build_parser().parse_args(
            ["update", "--version", "1.21", "--changelog-root", "somewhere"]
        )


def test_templates_are_inside_the_package_and_not_beside_it() -> None:
    # They are shipped with the code, so they move with it. If this ever became
    # `REPO_ROOT / "templates"` the app would serve nothing from a fresh clone.
    #
    # They sit beside the one package that renders them, so this asks for
    # containment rather
    # than for a direct parent -- the claim being pinned is "shipped with the
    # code", and that is what containment says. The depth is app/'s business.
    assert paths.PACKAGE_ROOT in paths.TEMPLATES_ROOT.parents
    assert paths.TEMPLATES_ROOT.parent.name == "app"


def test_the_reports_are_inside_the_package_and_the_manual_is_not() -> None:
    # `docs/` is the manual -- how to use this and how it works -- and a reader
    # who wants that never needs `unknown-indexes.md`.
    # Asserting both sides, because the split only means something if the
    # generated reports stay out of the manual: a tool re-pointed at DOCS_ROOT
    # would rebuild the pile this separated, and every file exists either way.
    assert paths.REPORTS_ROOT.parent == paths.PACKAGE_ROOT
    assert paths.DOCS_ROOT.parent == paths.REPO_ROOT
    assert paths.REPORTS_ROOT.parent != paths.DOCS_ROOT.parent


def test_every_regenerable_directory_is_under_one_parent() -> None:
    # The layout is what teaches the difference: `generated/` can be deleted at
    # any moment and rebuilt from the installed game with two commands.
    # One such folder, the main checkout's; a worktree writes only its overlay inside it.
    for root in (paths.SECTIONS_ROOT, paths.EXPORTED_ROOT):
        assert root.parent == paths.GENERATED_ROOT
    assert paths.CACHE_ROOT.parent == paths.SHARED_GENERATED_ROOT
    assert paths.GENERATED_ROOT in (paths.SHARED_GENERATED_ROOT, paths.OVERLAY_ROOT)
    assert paths.SHARED_GENERATED_ROOT.parent == paths.MAIN_CHECKOUT


def test_the_archive_is_not_under_generated() -> None:
    # Decisions 50 and 102. `generated/` can be deleted; `archive/` holds the only
    # copies of the game files there will ever be. A layout that puts one inside
    # the other invites exactly the mistake it should be preventing.
    assert paths.ARCHIVE_ROOT.parent == paths.REPO_ROOT
    assert not paths.ARCHIVE_ROOT.is_relative_to(paths.GENERATED_ROOT)


def test_the_defaults_the_cli_hands_out_are_these_roots() -> None:
    args = build_parser().parse_args(["export", "--version", "1.19"])
    assert args.sections_root == paths.SECTIONS_ROOT
    assert args.exported_root == paths.EXPORTED_ROOT



def test_the_run_log_is_regenerable_output_and_not_archived() -> None:
    # The app's record of what it ran. Losing it costs the history and nothing
    # else, so it belongs under `generated/` -- putting it in the archive would
    # mix app noise into the one directory that holds only captures.
    assert paths.RUN_LOG.parent == paths.SHARED_GENERATED_ROOT
    assert not paths.RUN_LOG.is_relative_to(paths.ARCHIVE_ROOT)
