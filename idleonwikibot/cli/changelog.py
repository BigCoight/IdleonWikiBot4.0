"""``changelog`` -- the four comparisons in one report, read out of the archive.

Where the four ``*-diff`` commands each read one artefact off disk, this reads two
whole captures and runs all four against them, handling the case the standalone
commands cannot: a capture that never held what a comparison needs renders as
"not comparable", never as "no changes".

``--rederive`` is the switch between the two honest answers. Without it the report
says what changed *between these builds as we saw them at the time*; with it both
sides are rebuilt from their archived bundles with today's code, so it says what
changed *in the game*. It is never automatic -- a report that silently changes
what it means is how a patch came to look like it changed 272 cards.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.cli.common import add_archive_root, fail
from idleonwikibot.store.archive import Archive
from idleonwikibot.store.rederive import CannotRederive, rederive_pair
from idleonwikibot.store.report import (
    AT_THE_TIME,
    REDERIVED,
    build_changelog,
    write_markdown,
)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    changelog = subcommands.add_parser(
        "changelog",
        help="The four comparisons in one report, read out of the archive.",
    )
    changelog.add_argument(
        "old", nargs="?", help="The earlier capture. Omit for the last two."
    )
    changelog.add_argument("new", nargs="?", help="The later capture.")
    changelog.add_argument(
        "--limit",
        type=int,
        help="One row limit for every section, overriding their own defaults.",
    )
    changelog.add_argument(
        "--markdown",
        type=Path,
        metavar="DIR",
        help="Also write the report to DIR/<label>.md. Off by default so that "
        "re-reading an old comparison cannot overwrite a patch's own report; "
        "`update` always writes one.",
    )
    changelog.add_argument(
        "--rederive",
        action="store_true",
        help="Rebuild both captures' artefacts from their archived bundles with "
        "today's code, so the report answers 'what changed in the game' rather "
        "than 'what changed between these builds as we saw them'. Needs a bundle "
        "on both sides. Never automatic: a report that silently changes what it "
        "means is how a patch came to look like it changed 272 cards.",
    )
    changelog.add_argument(
        "--strict", action="store_true", help="Exit non-zero when anything changed."
    )
    add_archive_root(changelog)
    changelog.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        old, new = archive.resolve_pair(args.old, args.new)
    except (KeyError, ValueError) as error:
        return fail(error)

    mode = AT_THE_TIME
    if args.rederive:
        try:
            old, new = rederive_pair(
                archive, (old, new), progress=lambda step: print(f"  {step} ...")
            )
        except CannotRederive as error:
            return fail(error)
        mode = REDERIVED

    changelog = build_changelog(old, new, limit=args.limit, mode=mode)
    print(changelog.render())
    if args.markdown is not None:
        print(f"written to {write_markdown(changelog, args.markdown)}")
    return 1 if args.strict and changelog.needs_attention else 0
