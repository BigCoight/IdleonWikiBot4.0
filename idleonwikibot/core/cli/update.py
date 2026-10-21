"""``update`` -- the whole of patch day in one command.

Reads the installed build, runs extraction, export and logic over it, files the
result in the archive with the game's own input files beside it, and prints what
changed since the last capture. Everything else in this package is that flow
taken apart.

It takes no ``--inputs`` flag, unlike ``archive capture``: it is reading the
installed build, so the inputs it has in hand are by definition that build's.

**It takes no name either.** There is no ``--label`` -- *label* is this
project's word for the annotation on a hash, and it leaked implementation into
the command line -- and ``--version`` is an *override* rather than a requirement.
A bare ``update`` reads the installed build, hashes it, and
either reports the capture that hash already has -- costing a hash and a
sentence -- or names the new build out of ``RANDOlist`` and captures it.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from idleonwikibot.core.cli import progress
from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    add_workers,
    export_cache,
    fail,
)
from idleonwikibot.core.extract.source import GameNotFound
from idleonwikibot.core.store.archive import Archive, LabelConflict
from idleonwikibot.core.store.capture import CaptureError
from idleonwikibot.core.store.naming import CannotName
from idleonwikibot.core.store.update import STAGES, UpdateResult, run_update

#: Exit code for a run whose work is on disk and whose report failed. Distinct
#: from `common.fail`'s 2, which means what the arguments named is not there,
#: and from 0: a person reading 0 after a traceback re-runs patch day for
#: nothing, and a person reading 2 goes looking for a capture that is fine.
REPORT_FAILED = 3


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    update = subcommands.add_parser(
        "update",
        help="Read the installed build, archive it, and report what changed.",
    )
    update.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js. Omit to read it from the Steam install.",
    )
    update.add_argument(
        "--version",
        help="What to call this build, e.g. 1.20. Omit it: the build states its "
        "own version in RANDOlist and a hotfix takes the next unused letter, so "
        "this is an override for when that inference is wrong.",
    )
    update.add_argument(
        "--game-dir",
        type=Path,
        help="The game's install directory, skipping Steam auto-discovery.",
    )
    update.add_argument(
        "--pak",
        type=Path,
        help="An explicit default.pak. Without it there are no content hashes, "
        "so no image blobs and no redrawn-art report.",
    )
    update.add_argument(
        "--force",
        action="store_true",
        help="Rebuild and re-capture a bundle that is already in the archive.",
    )
    update.add_argument(
        "--at-the-time",
        action="store_true",
        help="Compare against the previous capture's artefacts as it recorded "
        "them, rather than re-deriving it with today's code. The report then "
        "counts fields our own models gained and rules our own renderer rewrote "
        "as though this patch changed them.",
    )
    update.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero when the patch changed something worth looking at.",
    )
    # No --changelog-root: the page is written beside that build's other
    # exported output, so --exported-root already says where it goes.
    add_exported_root(update)
    add_archive_root(update)
    add_common(update)
    add_workers(update)
    update.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    progress.stages(*STAGES)
    exported = progress.counter("repositories")
    try:
        result = run_update(
            label=args.version,
            archive=archive,
            sections_root=args.sections_root,
            exported_root=args.exported_root,
            bundle=args.bundle,
            game_dir=args.game_dir,
            pak_path=args.pak,
            force=args.force,
            at_the_time=args.at_the_time,
            progress=progress.stage,
            count=exported,
            workers=args.workers,
            cache=export_cache(args),
        )
    except (
        GameNotFound,
        CaptureError,
        CannotName,
        LabelConflict,
        FileNotFoundError,
    ) as error:
        return fail(error)

    try:
        return report(result, strict=args.strict)
    except Exception as error:  # noqa: BLE001 -- see below
        # **A code of its own, because the capture is not what failed.** By the
        # time anything here runs, extraction, export, deciphering, the archive
        # entry and every wiki page are written and correct; what is left is
        # printing them. Letting that leave as an ordinary traceback says the
        # patch failed, which sends a person to re-run a run that has already
        # done its work -- and 1.21 is the build it happened on.
        #
        # Broad on purpose: this catches the reporting bug nobody has found
        # yet, and the alternative is naming the one exception that was found.
        print(f"error: the capture is written; reporting it failed: {error}",
              file=sys.stderr)
        return REPORT_FAILED


def report(result: UpdateResult, *, strict: bool) -> int:
    """Print what the run did, and say whether anything wants attention.

    **Its own function because it is the half that failed.** Capturing 1.21
    wrote every file correctly and then crashed listing them, and nothing could
    exercise the listing without running the whole of patch day first. Reporting
    a result is a function of that result, so it takes one.
    """
    if result.already is not None:
        entry = result.already
        print(
            f"the installed build is already captured as {entry.label} "
            f"({entry.short_hash}, captured {entry.captured})"
        )
        print("Nothing was rebuilt. Pass --force to do it anyway.")
        return 0

    assert result.report is not None and result.captured is not None
    print()
    print(f"{result.source.origin}")
    print(f"  bundle sha256     : {result.source.short_hash}")
    if result.source.build_id:
        print(f"  steam build       : {result.source.build_id}")
    print(f"  sections          : {result.report.extracted}")
    if result.export is not None:
        print(f"  repositories      : {len(result.export.built)}")
        if result.export.reused:
            print(f"  reused unchanged  : {len(result.export.reused)} of them")
    print(f"  logic pages       : {result.rules}")
    print(f"  mirrored to latest: {result.mirrored} files")
    print()
    print(result.captured.render())
    print()
    for line in report_page_lines(result):
        print(line)

    if result.changelog is None:
        print(result.no_changelog)
        return 0
    print(result.changelog.render())
    print(f"written to {result.page}")
    for line in page_lines(result.wiki_root, result.wiki_pages):
        print(line)
    return 1 if strict and result.changelog.needs_attention else 0


def report_page_lines(result: UpdateResult) -> list[str]:
    """Where the report page is, and how much it lists under each heading."""
    page = result.report_page
    if page is None:
        return []
    return [
        f"update report: {result.report_path} (in the app: /report?version={page.label})",
        f"  what broke : {len(page.refused_facts)} refused fact(s), "
        f"{len(page.failed_repositories)} failed repositor(ies), "
        f"{len(page.new_problems)} repositor(ies) with new problems",
        f"  reused     : {len(page.reused_repositories)} repositor(ies) copied from the last export",
        f"  what's new : {len(page.new_sections)} section(s), {len(page.new_columns)} column(s), "
        f"{len(page.new_unnamed)} unnamed column(s), {len(page.new_code)} code entr(ies)",
        "",
    ]


def page_lines(root: Path | None, pages: list[Path]) -> list[str]:
    """The wiki pages a patch wrote, named under the tree they were written to.

    Named rather than counted: these are what gets published, and a person
    deciding whether to upload wants to see which pages a patch produced.

    **The root is passed in, from the writer.** Taking the first page's parent
    for it reads one page's category as the whole tree -- a changelog page is
    filed `<Category>/<Repo>.txt` -- so page one gives `changes/Arcade` and the
    first page in any other category raises against it. It needs a patch
    spanning two categories to show at all, and 1.21 spanned eight; the run
    crashed here after every one of its 24 pages was written correctly.

    A page outside the root, or no root at all, is printed in full rather than
    dropped or raised on. This is the report at the end of a run whose work is
    already done, and a listing is not worth failing it over.
    """
    if not pages:
        return []
    out = [f"{len(pages)} wiki changelog page(s) -> {root}"]
    for path in pages:
        shown = path
        if root is not None:
            try:
                shown = path.relative_to(root)
            except ValueError:
                shown = path
        out.append(f"  {shown.as_posix()}")
    return out
