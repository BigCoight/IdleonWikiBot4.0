"""``changelog`` -- the four comparisons in one report, read out of the archive.

Where the four ``*-diff`` commands each read one artefact off disk, this reads two
whole captures and runs all four against them, handling the case the standalone
commands cannot: a capture that never held what a comparison needs renders as
"not comparable", never as "no changes".

**The report is written, not only printed.** It goes to
``exported/<new label>/``, which is the capture being reported -- so re-reading
1.19 against 1.20 rewrites 1.20's own page, which is the page it should write,
and last run's pages are cleared rather than left behind. ``--markdown DIR``
sends it elsewhere and ``--no-markdown`` suppresses it.

**Writing is the default, and a guard against it would be one that outlived
what it guarded.** "Re-reading an old comparison cannot overwrite a patch's own
report" holds only while the pages are flat files named for the label; keyed to
the capture, re-reading 1.19 against 1.20 rewrites 1.20's own page, which is the
page it should write.

``--rederive`` is the switch between the two honest answers. Without it the report
says what changed *between these builds as we saw them at the time*; with it both
sides are rebuilt from their archived bundles with today's code, so it says what
changed *in the game*.

**One case re-derives without being asked: a pair rendered by different code.**
The archive stores the deciphered logic as *text*, so a rewrite rule of ours
makes every stored rule read as changed -- 1.20b -> 1.20c reported 247 changed
rules against a true 20 for that reason alone. Where the two captures'
``renderer_version`` differ there is no at-the-time answer worth printing: the
older text was written by code that no longer exists, and a count taken from it
measures our own reformatting. So both sides are rebuilt and the report says, in
its own heading and above every page it writes, that it did. Everything else
stays explicit -- a shape change still asks, because an old export is still a
real record of what we exported.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import add_archive_root, add_exported_root, fail
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.new import write_new
from idleonwikibot.core.store.rederive import CannotRederive, rederive_pair
from idleonwikibot.core.store.report import (
    AT_THE_TIME,
    REDERIVED,
    build_changelog,
    renderer_moved,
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
        help="Write the pages under DIR/<new label>/ rather than into the "
        "export. The export is the default.",
    )
    changelog.add_argument(
        "--no-markdown",
        action="store_true",
        help="Print the report and write nothing.",
    )
    changelog.add_argument(
        "--colour",
        action="store_true",
        help="Draw each changed rule in its kinds as well as its marks. Off by "
        "default: the marks are what the page is for and they land either way, "
        "while the colour is a `<span style>` per token that GitHub strips and "
        "a person reading the source cannot. The app colours these pages "
        "whatever this says.",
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
    add_exported_root(changelog)
    add_archive_root(changelog)
    changelog.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        old, new = archive.resolve_pair(args.old, args.new)
    except (KeyError, ValueError) as error:
        return fail(error)

    mode = AT_THE_TIME
    moved = renderer_moved(old, new)
    if args.rederive or moved is not None:
        if moved is not None and not args.rederive:
            print(f"  {moved}")
        try:
            old, new = rederive_pair(
                archive, (old, new), progress=lambda step: print(f"  {step} ...")
            )
            mode = REDERIVED
        except CannotRederive as error:
            # Asked for explicitly, it is an error: the reader wanted the
            # re-derived answer and cannot have it. Reached on our own because
            # the renderer moved, it is not -- the sections, data and asset
            # comparisons are all still worth having, and refusing them would
            # cost a reader four answers to protect them from one. The rule
            # count is the part that cannot be trusted, and it says so itself.
            if args.rederive:
                return fail(error)
            print(f"  {error}")
            print(
                "  the three comparisons a rendering cannot distort are still "
                "made; the count of changed rules below is not the game's and "
                "must not be read as it"
            )

    changelog = build_changelog(old, new, limit=args.limit, mode=mode)
    print(changelog.render())
    if not args.no_markdown:
        destination = args.markdown or args.exported_root
        print(f"written to {write_markdown(changelog, destination, args.colour)}")
        # `new/` is written here because this is the only command holding two
        # captures, and it is written beside the pages for the same reason they
        # are keyed to the new capture: it is that build's own report of what it
        # brought. It says which pair it is a diff of, on the page.
        print(f"what arrived  {write_new(changelog, args.exported_root)}")
    return 1 if args.strict and changelog.needs_attention else 0
