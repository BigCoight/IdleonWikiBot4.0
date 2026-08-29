"""``update`` -- the whole of patch day in one command.

Reads the installed build, runs extraction, export and logic over it, files the
result in the archive with the game's own input files beside it, and prints what
changed since the last capture. Everything else in this package is that flow
taken apart.

It takes no ``--inputs`` flag, unlike ``archive capture``: it is reading the
installed build, so the inputs it has in hand are by definition that build's.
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
from idleonwikibot.core.store.update import run_update


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    update = subcommands.add_parser(
        "update",
        help="Read the installed build, archive it, and report what changed.",
    )
    update.add_argument(
        "bundle",
        type=Path,
        nargs="?",
        help="Path to an N.js. Omit to read it from the Steam install.",
    )
    update.add_argument(
        "--label",
        required=True,
        help="What to call this build, e.g. 1.20. Must be given: the game reads "
        "its version from the server, so nothing in the bundle supplies one.",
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
            label=args.label,
            archive=archive,
            sections_root=args.sections_root,
            exported_root=args.exported_root,
            bundle=args.bundle,
            game_dir=args.game_dir,
            pak_path=args.pak,
            force=args.force,
            progress=lambda step: print(f"  {step} ...", flush=True),
        )
    except (GameNotFound, CaptureError, LabelConflict, FileNotFoundError) as error:
        return fail(error)

    if result.already is not None:
        entry = result.already
        print(
            f"already captured as {entry.label} ({entry.short_hash}, "
            f"captured {entry.captured})"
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
    return 1 if args.strict and result.changelog.needs_attention else 0
