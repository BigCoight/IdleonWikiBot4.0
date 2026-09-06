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
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.extract.source import GameNotFound
from idleonwikibot.core.store.archive import Archive, LabelConflict
from idleonwikibot.core.store.capture import CaptureError
from idleonwikibot.core.store.naming import CannotName
from idleonwikibot.core.store.update import run_update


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
    update.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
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
            progress=lambda step: print(f"  {step} ...", flush=True),
        )
    except (
        GameNotFound,
        CaptureError,
        CannotName,
        LabelConflict,
        FileNotFoundError,
    ) as error:
        return fail(error)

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
    print(f"  logic pages       : {result.rules}")
    print(f"  mirrored to latest: {result.mirrored} files")
    print()
    print(result.captured.render())
    print()

    if result.changelog is None:
        print(result.no_changelog)
        return 0
    print(result.changelog.render())
    print(f"written to {result.page}")
    if result.wiki_pages:
        # Named rather than counted: these are what gets published, and a person
        # deciding whether to upload wants to see which pages a patch produced.
        where = result.wiki_pages[0].parent
        print(f"{len(result.wiki_pages)} wiki changelog page(s) -> {where}")
        for path in result.wiki_pages:
            print(f"  {path.relative_to(where).as_posix()}")
    return 1 if args.strict and result.changelog.needs_attention else 0
