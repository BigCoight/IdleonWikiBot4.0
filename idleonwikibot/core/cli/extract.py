"""``extract`` -- parse a bundle into one JSON file per data section.

The first stage of the pipeline, and the only one that reads JavaScript. It takes
the bundle from the Steam install unless told otherwise, so there is no
copy-it-out-of-the-asar step; 3.0 needed the file extracted by hand and run
through prettier first.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from idleonwikibot.core.cli.common import add_common, fail
from idleonwikibot.core.extract.pak import PakError, load_pak
from idleonwikibot.core.extract.runner import extract_bundle
from idleonwikibot.core.extract.source import GameNotFound, load_bundle


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    extract = subcommands.add_parser(
        "extract", help="Parse a bundle and write one JSON file per data section."
    )
    extract.add_argument(
        "bundle",
        type=Path,
        nargs="?",
        help="Path to an N.js. Omit to read it from the Steam install.",
    )
    extract.add_argument(
        "--version",
        required=True,
        help="Game version, e.g. 1.19. Not stored in the bundle -- the game reads "
        "it from the server -- so it must be given.",
    )
    extract.add_argument(
        "--game-dir",
        type=Path,
        help="The game's install directory, skipping Steam auto-discovery.",
    )
    extract.add_argument(
        "--pak",
        type=Path,
        help="An explicit default.pak. Holds the table that names the numbered "
        "sprites, backgrounds and sounds; found in the install by default.",
    )
    add_common(extract)
    extract.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.bundle is not None and not args.bundle.is_file():
        return fail(f"no such file: {args.bundle}")
    try:
        source = load_bundle(args.bundle, args.game_dir)
    except GameNotFound as error:
        return fail(error)

    # The blob beside the bundle holds Stencyl's resource table, which is what
    # names `sprite-673-54.png`. Its absence costs those names, nothing else.
    pak = None
    pak_error = None
    try:
        pak = load_pak(path=args.pak)
    except (PakError, GameNotFound) as error:
        pak_error = error

    started = time.monotonic()
    report = extract_bundle(source, args.version, args.sections_root, pak=pak)
    elapsed = time.monotonic() - started

    print(f"{source.origin}")
    print(f"  -> {args.sections_root / args.version}")
    print(f"  bundle sha256     : {source.short_hash}")
    if source.build_id:
        print(f"  steam build       : {source.build_id}")
    print(f"  definitions found : {report.total_definitions}")
    print(f"  data candidates   : {report.candidates}")
    print(f"  extracted         : {report.extracted}")
    print(f"  empty (skipped)   : {report.empty}")
    print(f"  not data          : {report.failed}")
    if pak_error is not None:
        print(f"  assets            : not named ({pak_error})")
    print(f"  elapsed           : {elapsed:.1f}s")
    return 0
