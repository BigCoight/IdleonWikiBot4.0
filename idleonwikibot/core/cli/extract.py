"""``extract`` -- parse a bundle into one JSON file per data section.

The first stage of the pipeline, and the only one that reads JavaScript. It takes
the bundle from the Steam install unless told otherwise, so there is no
copy-it-out-of-the-asar step; 3.0 needed the file extracted by hand and run
through prettier first.

``--version`` names **a build the archive holds**, and its archived ``N.js`` is
what gets parsed (decision 172). That is new: it used to name only the directory
the output went into, while the bundle read was whatever Steam had on disk -- so
``extract --version 1.19`` the morning after a patch wrote the *new* build's
sections under the old build's name, and nothing said so. ``logic`` had a guard
against exactly that and this command had none, while being upstream of
``export`` and all four diffs.

Resolving the label through the archive is what removes the case rather than
refusing it: all 49 captures have their bundle, so naming one now gets one.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import add_version, bundle_for
from idleonwikibot.core.extract.pak import PakError, load_pak
from idleonwikibot.core.extract.runner import extract_bundle
from idleonwikibot.core.extract.source import BundleSource, GameNotFound
from idleonwikibot.core.store.archive import Archive, MissingArtefact


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    extract = subcommands.add_parser(
        "extract", help="Parse a bundle and write one JSON file per data section."
    )
    extract.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js, overriding --version. Omit to read the bundle "
        "--version names, or the Steam install when neither is given.",
    )
    add_version(extract)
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
    add_archive_root(extract)
    extract.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.bundle is not None and not args.bundle.is_file():
        return fail(f"no such file: {args.bundle}")
    archive = Archive(args.archive_root)
    try:
        resolved = bundle_for(archive, args.version, args.bundle, args.game_dir)
    except (GameNotFound, MissingArtefact) as error:
        return fail(error)
    resolved.report()
    source = resolved.source
    assert source is not None
    label = resolved.label or _hash_name(source)

    # The blob beside the bundle holds Stencyl's resource table, which is what
    # names `sprite-673-54.png`. Its absence costs those names, nothing else.
    pak = None
    pak_error = None
    try:
        pak = load_pak(path=args.pak)
    except (PakError, GameNotFound) as error:
        pak_error = error

    started = time.monotonic()
    report = extract_bundle(source, label, args.sections_root, pak=pak)
    elapsed = time.monotonic() - started

    print(f"  -> {args.sections_root / label}")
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


def _hash_name(source: BundleSource) -> str:
    """What to call the output directory for a bundle nothing has named.

    The short hash, which is what `sweep` already writes for a recovered build
    it cannot name (`generated/sections/1a45d0b87905/`). A guessed label would
    be worse than a hash: the hash is true and obviously provisional, where
    `1.21` would look like somebody had decided.
    """
    print(
        f"no --version given for an explicit --bundle; writing under the "
        f"bundle's own hash, {source.short_hash}"
    )
    return source.short_hash
