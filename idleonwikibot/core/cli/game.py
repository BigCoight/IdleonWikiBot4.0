"""``game`` -- report the located Steam install and the bundle inside it.

The one command that answers "is the tooling pointed at anything?" before any of
the others is run. It also says out loud what nothing else can supply: the game
carries no version number of its own, so every other command needs one given.
"""

from __future__ import annotations

import argparse
from datetime import datetime

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.extract.source import (
    BUNDLE_PATH,
    GameNotFound,
    find_game,
    load_bundle,
)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    game = subcommands.add_parser(
        "game", help="Show the located Steam install and the bundle inside it."
    )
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
    print()
    print("The game version is not in the bundle (it is fetched from the server),")
    print("so pass it yourself: python -m idleonwikibot extract --version <n>")
    return 0
