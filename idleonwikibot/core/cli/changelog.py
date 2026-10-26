"""``changelog`` -- the five comparisons in one report, read out of the archive.

Where the ``*-diff`` commands each read one artefact off disk, this reads two
whole captures and runs all five against them, handling the case the standalone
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

**A pair that needs re-deriving is re-derived, and the run says it did.** Either
capture's artefacts being at a format or renderer this code no longer writes is
enough: what this project's own models and rewriting gained or lost between two
builds is otherwise reported as the game's, and 1.20b -> 1.20c then reports 247
changed rules against a true 20. Both sides are rebuilt from their
archived bundles, or neither. The rule is :func:`store.rederive.behind`.

``--at-the-time`` is how the other honest answer is asked for: the artefacts as
each capture recorded them, which says what changed *between these builds as
this project saw them* rather than what changed *in the game*. It is the same flag
``wiki-changes`` carries, and the report still says which of the two it holds, in
its own heading and above every page it writes.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli import progress
from idleonwikibot.core.cli.common import add_archive_root, add_exported_root, fail
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.new import write_new
from idleonwikibot.core.store.rederive import (
    CannotRederive,
    needs_rederiving,
    rederive_pair,
)
from idleonwikibot.core.store.report import (
    AT_THE_TIME,
    MAP_PICTURES,
    REDERIVED,
    build_changelog,
    write_markdown,
)

#: What a run with ``--app-cache`` reports to the app's progress bar.
APP_CACHE_STAGES = ("re-deriving the builds where they are behind", "comparing and keeping the comparison")

def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    changelog = subcommands.add_parser(
        "changelog",
        help="The five comparisons in one report, read out of the archive.",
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
        "--at-the-time",
        action="store_true",
        help="Compare the artefacts as each capture recorded them, rather than "
        "re-deriving both with today's code. Faster, and the report then counts "
        "fields our own models gained and rules our own renderer rewrote as "
        "though the game changed them.",
    )
    changelog.add_argument(
        "--rebuild",
        action="store_true",
        help="Re-derive both builds even if a cached re-derivation is there. "
        "The cache is keyed on the format and renderer versions, which are "
        "assigned at merge -- so a branch that has changed a model but not yet "
        "bumped the format is served a report built before that change, with a "
        "line saying it read the cache. This is the way past it.",
    )
    changelog.add_argument(
        "--no-map-pictures",
        action="store_true",
        help="Do not draw the maps that changed. Every one is still named and "
        "what moved on it still said; only the three pictures per map are "
        "skipped. Drawing reads both captures' bundles and packed art, so it "
        "is the slow part of a report on a patch that moved a town.",
    )
    changelog.add_argument(
        "--strict", action="store_true", help="Exit non-zero when anything changed."
    )
    changelog.add_argument(
        "--app-cache",
        action="store_true",
        help="Also build the comparison the app's changelog pages draw, and keep it, "
        "so they open at once. The app runs this when a page asks for a pair it has not kept.",
    )
    add_exported_root(changelog)
    add_archive_root(changelog)
    changelog.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.app_cache:
        progress.stages(*APP_CACHE_STAGES)
    archive = Archive(args.archive_root)
    try:
        old, new = archive.resolve_pair(args.old, args.new)
    except (KeyError, ValueError) as error:
        return fail(error)

    mode = AT_THE_TIME
    why = needs_rederiving((old, new))
    if args.app_cache:
        progress.stage(APP_CACHE_STAGES[0])
    if not args.at_the_time and (why is not None or args.rebuild):
        if why is not None:
            print(f"  {why}")
        try:
            old, new = rederive_pair(
                archive,
                (old, new),
                progress=lambda step: print(f"  {step} ...", flush=True),
                rebuild=args.rebuild,
            )
            mode = REDERIVED
        except CannotRederive as error:
            # Not fatal. The sections, data and asset comparisons are all still
            # worth having, and refusing them would cost a reader four answers to
            # protect them from one; the count of changed rules is the part that
            # cannot be trusted, and the report says so itself. `--rebuild` is
            # the exception: it was typed to get past a cache, so a run that
            # cannot rebuild at all did not do what it was asked.
            if args.rebuild:
                return fail(error)
            print(f"  {error}")
            print(
                "  the three comparisons a rendering cannot distort are still "
                "made; the count of changed rules below is not the game's and "
                "must not be read as it"
            )

    if args.app_cache:
        from idleonwikibot.core.app.views.comparison import keep_comparison

        progress.stage(APP_CACHE_STAGES[1])
        kept = keep_comparison(archive, old, new, mode)
        print(f"kept the app's comparison of {old.label} -> {new.label}")
        if args.no_markdown:
            print(kept.changelog.render())
            return 1 if args.strict and kept.changelog.needs_attention else 0

    # The pictures are linked from the index, so they are drawn beside it --
    # which means the destination has to be settled before the report is built
    # rather than when it is written.
    destination = args.markdown or args.exported_root
    pictures = None
    if not args.no_markdown and not args.no_map_pictures:
        pictures = destination / new.label / MAP_PICTURES
    changelog = build_changelog(
        old, new, limit=args.limit, mode=mode, pictures=pictures
    )
    print(changelog.render())
    if not args.no_markdown:
        print(f"written to {write_markdown(changelog, destination, args.colour)}")
        # `new/` is written here because this is the only command holding two
        # captures, and it is written beside the pages for the same reason they
        # are keyed to the new capture: it is that build's own report of what it
        # brought. It says which pair it is a diff of, on the page.
        print(f"what arrived  {write_new(changelog, args.exported_root)}")
    return 1 if args.strict and changelog.needs_attention else 0
