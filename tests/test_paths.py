"""The roots, pinned -- a root that resolves somewhere plausible and wrong is the
quiet failure this project refuses.

Every one of these is derived from ``__file__``, so none of them raises when it is
wrong. `generated/exported` instead of `exported` writes a whole export into a
directory nobody looks in and reports success; `archive/` off by one level makes
the one directory with no second copy invisible. The mistake is silent, which is
why it is asserted rather than looked at.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from idleonwikibot import paths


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
    assert (paths.OVERRIDES_DIR / "versions.toml").is_file()
    assert paths.DOCS_ROOT.is_dir()
    assert paths.CHANGELOG_ROOT.is_dir()
    assert paths.CHANGES_ROOT.is_dir()
    assert (paths.TEMPLATES_ROOT / "app" / "base.html").is_file()


def test_the_overrides_are_inside_the_package() -> None:
    # Decision 115. Being hand-edited was the argument for the root, and it loses
    # to these being data the package needs in order to run -- like `templates/`,
    # which the test below pins for the same reason. Asserting existence alone
    # would not have caught the move: the files exist either way.
    assert paths.OVERRIDES_DIR.parent == paths.PACKAGE_ROOT


def test_the_changelog_is_output_and_the_fragments_are_not() -> None:
    # Two directories that were both at the root and are now in opposite places,
    # because they are opposite things. `update` *writes* the changelog, so it
    # belongs with the other output; a task worker writes a release fragment, so
    # it belongs with the rest of the task material.
    assert paths.CHANGELOG_ROOT.parent == paths.EXPORTED_ROOT
    assert paths.CHANGES_ROOT.parent == paths.REPO_ROOT / ".claude"


def test_the_changelog_pages_are_not_ignored_though_generated_is() -> None:
    """The trap decision 115 exists to defuse.

    `generated/` is gitignored and these pages are the only part of a patch's
    record git holds, because the archive is local. A `.gitignore` written the
    obvious way -- `generated/` rather than `generated/*` -- stops git descending
    and makes the negation rule below it unreachable, so a future page is never
    added and the files sit there on disk looking saved.

    Asked of `check-ignore` rather than `ls-files`, because a tracked file stays
    tracked after it becomes ignored: the damage shows up only on the *next*
    page, which is far too late to notice.
    """
    def ignored(path: Path) -> bool:
        return (
            subprocess.run(
                ["git", "check-ignore", "-q", str(path)],
                cwd=paths.REPO_ROOT,
                capture_output=True,
            ).returncode
            == 0
        )

    pages = sorted(paths.CHANGELOG_ROOT.glob("*.md"))
    assert pages
    assert not any(ignored(page) for page in pages)
    # A page that does not exist yet is the case that actually matters.
    assert not ignored(paths.CHANGELOG_ROOT / "9.99.md")
    # ...and the rest of the tree is still ignored, or the rule is too wide.
    assert ignored(paths.SECTIONS_ROOT)
    assert ignored(paths.EXPORTED_ROOT / "1.19")


def test_templates_are_inside_the_package_and_not_beside_it() -> None:
    # They are shipped with the code, so they move with it. If this ever became
    # `REPO_ROOT / "templates"` the app would serve nothing from a fresh clone.
    assert paths.TEMPLATES_ROOT.parent == paths.PACKAGE_ROOT


def test_every_regenerable_directory_is_under_one_parent() -> None:
    # The layout is what teaches the difference: `generated/` can be deleted at
    # any moment and rebuilt from the installed game with two commands.
    for root in (paths.SECTIONS_ROOT, paths.EXPORTED_ROOT, paths.CACHE_ROOT):
        assert root.parent == paths.GENERATED_ROOT
    assert paths.GENERATED_ROOT.parent == paths.REPO_ROOT


def test_the_archive_is_not_under_generated() -> None:
    # Decisions 50 and 102. `generated/` can be deleted; `archive/` holds the only
    # copies of the game files there will ever be. A layout that puts one inside
    # the other invites exactly the mistake it should be preventing.
    assert paths.ARCHIVE_ROOT.parent == paths.REPO_ROOT
    assert not paths.ARCHIVE_ROOT.is_relative_to(paths.GENERATED_ROOT)


def test_the_defaults_the_cli_hands_out_are_these_roots() -> None:
    from idleonwikibot.cli import build_parser

    args = build_parser().parse_args(["export", "--version", "1.19"])
    assert args.sections_root == paths.SECTIONS_ROOT
    assert args.exported_root == paths.EXPORTED_ROOT
