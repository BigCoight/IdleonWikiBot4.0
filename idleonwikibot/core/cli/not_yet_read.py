"""``not-yet-read`` -- list what a build holds that the bot does not read.

Writes ``not_yet_read.json`` beside the build's export, the file the app's two
"Not yet read" pages and the update report read. ``update`` writes it on every
capture; this writes it for a build already captured, or again after the
repositories or facts changed.

It needs the build's sections, its export's ``logic/_rules.json`` and
``logic/_handlers.json`` (``update`` and ``logic --markdown`` write both), and its bundle in
the archive. It takes minutes: a parse of the bundle, a pass of every fact and
a build of every repository.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli import progress
from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.cli.resolve import bundle_for
from idleonwikibot.core.coverage import not_yet_read
from idleonwikibot.core.extract.source import GameNotFound
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact

#: What a run reports, in order.
STAGES = ("reading the bundle", "tracing the facts and building every repository")


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "not-yet-read",
        help="List the tables, columns and code-held data no repository or fact reads.",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    command.add_argument(
        "--version",
        required=True,
        help="The captured build to list, e.g. 1.22.",
    )
    add_exported_root(command)
    add_archive_root(command)
    add_common(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    progress.stages(*STAGES)
    archive = Archive(args.archive_root)
    try:
        resolved = bundle_for(archive, args.version, None)
        source = resolved.source
        assert source is not None
        progress.note(f"the bundle of {args.version} is {source.short_hash}")
        progress.stage(STAGES[0])
        decipherer = Decipherer(args.version, source.data, sections_root=args.sections_root)
        progress.stage(STAGES[1])
        result = not_yet_read.gather(
            args.version, archive, args.sections_root, args.exported_root, decipherer
        )
    except (GameNotFound, MissingArtefact, FileNotFoundError, KeyError) as error:
        return fail(error)
    path = not_yet_read.write(result, args.exported_root)
    print(summary(result))
    print(f"Written to {path}")
    return 0


def summary(result: not_yet_read.NotYetRead) -> str:
    """The counts, with how many of each are new in this build."""
    against = f"new against {result.previous}" if result.previous else "no earlier build"

    def counted(entries: list[object]) -> str:
        new = sum(1 for one in entries if getattr(one, "new", False))
        return f"{len(entries)} ({new} new)"

    return "\n".join(
        [
            f"{result.label}, {against}:",
            f"  sections no repository reads   {counted(list(result.sections))}",
            f"  columns read but not exported  {counted(list(result.columns))}",
            f"  exported columns still unnamed {counted(list(result.unnamed))}",
            f"  code-held data no fact reads   {counted(list(result.code))}",
            f"  set aside: {result.read_by_facts} read by a fact, "
            f"{result.positions} screen positions, {result.not_data} not data",
        ]
    )
