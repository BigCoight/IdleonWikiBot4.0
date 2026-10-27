"""``unread-bonuses`` -- list the bonus rows whose text promises an effect the game's code never asks for.

A system the game reads by a literal number (``Thingies("ClamWorkBonus", 2, 0)``)
asks for each row it applies somewhere in its code; a row no call names is
shown in the game and applied nowhere. Prints each such row with its text, for
a person to check and, where the game is wrong, to report. Systems read with a
computed number are left out by name. A row a person has judged
(``overrides/names/unread_bonuses.toml``) is counted by its kind, the ones the code
does not keep are listed with why, and a verdict that no longer fits its row is
reported as stale. Writes nothing.
"""

from __future__ import annotations

import argparse
from collections import defaultdict

from idleonwikibot.core.bonuses.unread_rows import KINDS, unread_rows
from idleonwikibot.core.cli.common import add_archive_root
from idleonwikibot.core.cli.resolve import add_version, bundle_for
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.repos._core.version import Version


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
    kept = [(row, verdict) for row, verdict in found.judged if verdict.kind == "not applied"]
    if kept:
        print("text the code does not keep:")
        for row, verdict in kept:
            print(f"  {row.repository} {row.key}: {row.text} -- {verdict.why}")
    for verdict in found.stale:
        print(f"stale verdict: {verdict.repository} {verdict.key or ''} {verdict.text!r} covers no unread row now "
              f"(read by a call, or its text changed)")
    kinds = ", ".join(f"{sum(1 for _, v in found.judged if v.kind == kind)} {kind}" for kind in KINDS)
    print(f"{len(found.unread)} unjudged unread rows in {len(by_system)} systems; {len(found.judged)} judged ({kinds}); "
          f"{len(found.stale)} stale verdicts; {len(found.computed)} systems read by a computed number were not judged")
    return 0
