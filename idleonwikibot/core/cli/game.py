"""``game`` -- report the located Steam install and the bundle inside it.

The one command that answers "is the tooling pointed at anything?" before any of
the others is run, and now also "is this build already captured?".

It used to end by saying the game carries no version number of its own and every
other command therefore needs one given. **That was false**, and correcting it is
part of decision 174: `RANDOlist` carries the release banner and the banner names
the version. Measured across the whole archive -- 49 of 49 captures state one, 21
matching their label exactly and 28 agreeing via a hotfix suffix, none silent and
none ambiguous. So this reads it and prints it, beside the hash that is the real
identity (decision 27).

What the bundle does not carry is the hotfix letter: `1.20b`'s bundle says
`1.20`, exactly as `1.20`'s does, and correctly -- the letter is a human
annotation on a base version, and `update` infers it from what is already
captured rather than asking for it.
"""

from __future__ import annotations

import argparse
from datetime import datetime

from idleonwikibot.core.cli.common import add_archive_root, fail
from idleonwikibot.core.extract.source import (
    BUNDLE_PATH,
    GameNotFound,
    find_game,
    load_bundle,
)
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.stated_version import stated_version_of


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    game = subcommands.add_parser(
        "game",
        help="Show the located Steam install, the bundle inside it, and "
        "whether that build is captured.",
    )
    game.add_argument(
        "--stated",
        action="store_true",
        help="Also read the version the build states about itself. Off by "
        "default because it costs a parse of the 24 MB bundle -- about 14 "
        "seconds -- and the hash already answers the question this is asked "
        "for, which is whether the install is captured.",
    )
    add_archive_root(game)
    game.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        install = find_game()
        source = load_bundle()
    except GameNotFound as error:
        return fail(error)
    updated = "unknown"
    if install.last_updated and install.last_updated.isdigit():
        updated = datetime.fromtimestamp(int(install.last_updated)).isoformat(
            " ", "seconds"
        )
    print(f"install      : {install.directory}")
    print(f"steam build  : {install.build_id}")
    print(f"last updated : {updated}")
    print(f"bundle       : {'/'.join(BUNDLE_PATH)} ({len(source.data):,} bytes)")
    print(f"sha256       : {source.sha256}")

    archive = Archive(args.archive_root)
    captured = archive.find(source.sha256)
    print()
    if captured is not None:
        print(f"captured     : yes, as {captured.label} ({captured.captured})")
    else:
        # The one thing worth acting on, so it is the last line and it says the
        # whole command rather than a shape to fill in. Nothing needs naming any
        # more -- `update` reads the build's own stated version (decision 174).
        print("captured     : NO -- this build is not in the archive")
        print()
        print("Capture it, and see what the patch changed:")
        print("    python -m idleonwikibot update")

    if args.stated:
        stated = stated_version_of(source.data)
        print()
        if stated is None:
            print("states       : nothing -- no RANDOlist row names a version")
        else:
            print(f"states       : {stated}  (RANDOlist; the hotfix letter is not in it)")
    return 0
