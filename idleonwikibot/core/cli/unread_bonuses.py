"""``unread-bonuses`` -- list the bonus rows whose text promises an effect the game's code never asks for.

A system the game reads by a literal number (``Thingies("ClamWorkBonus", 2, 0)``)
asks for each row it applies somewhere in its code; a row no call names is
shown in the game and applied nowhere. Prints each such row with its text, for
a person to check and, where the game is wrong, to report. Systems read with a
computed number are left out by name. Writes nothing.
"""

from __future__ import annotations

import argparse
from collections import defaultdict

from idleonwikibot.core.bonuses.unread_rows import unread_rows
from idleonwikibot.core.cli.common import add_archive_root
from idleonwikibot.core.cli.resolve import add_version, bundle_for
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.repos.version import Version


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "unread-bonuses",
        help="List the bonus rows the game shows but its code never asks for by number: "
        "text that promises an effect nothing applies. Writes nothing.",
        description=__doc__.splitlines()[0].split(" -- ", 1)[1],
    )
    add_version(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    resolved = bundle_for(Archive(args.archive_root), args.version)
    resolved.report()
    assert resolved.source is not None
    found = unread_rows(resolved.source.data, Version(resolved.label))
    by_system: dict[str, list[str]] = defaultdict(list)
    for one in found.unread:
        by_system[one.repository].append(f"  {one.key}: {one.text}")
    for system, lines in sorted(by_system.items()):
        print(f"{system} ({len(lines)})")
        print("\n".join(lines))
    print(f"{len(found.unread)} unread rows in {len(by_system)} systems; "
          f"{len(found.computed)} systems read by a computed number were not judged")
    return 0
