"""``naming`` -- what is named, what is proposed, and what nothing reaches.

Six backlogs answered in one shape. Bare, it prints the split per subject and
the first screen of the review queue; ``--report`` writes the whole thing to
``reports/naming.md``; ``--subject`` narrows to one.

**This command names nothing and binds nothing.** It runs the routes, records
what they found, and prints it. Confirming a proposal is a person's act, done in
the app or by editing the file the app would edit, and no flag here does it in
bulk or otherwise.

**Coverage is measured over rows with a verdict, not rows with a name.**
``unreachable`` is the most common answer and it is a real one: a run reporting
everything named while inventing names for what no route reaches has failed the
question it was asked.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import add_archive_root, add_exported_root, fail
from idleonwikibot.core.cli.resolve import add_version, bundle_for
from idleonwikibot.core.extract.source import GameNotFound
from idleonwikibot.core.logic.rules import load_rules
from idleonwikibot.core.naming import collect, persist, report
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.paths import REPORTS_ROOT

#: How many queue rows a bare run shows. A screen, not a listing: the whole
#: point of the ordering is that the top of it is where the reading is worth
#: doing, and a thousand rows in a terminal is the list this replaces.
SCREEN = 20


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    naming = subcommands.add_parser(
        "naming",
        help="What is named, what is proposed, and what no route reaches.",
    )
    add_version(naming)
    naming.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js, overriding --version. Omit to read the bundle "
        "--version names.",
    )
    naming.add_argument(
        "--subject",
        help="One subject only, e.g. `save slot`. Omit for every subject.",
    )
    naming.add_argument(
        "--source",
        type=Path,
        help="The 3.0 tree, so the unread-table subject can say which tables "
        "were within its reach. Optional.",
    )
    naming.add_argument(
        "--write-proposals",
        action="store_true",
        help="Write every proposal that carries a name into the hand-maintained "
        "file that can print it, with its route and its confidence. Off by "
        "default and never a decision: entries are written `proposed`, an entry "
        "already in a file is left exactly as it is, and nothing is promoted to "
        "`confirmed` here or anywhere else. A proposal only reaches a rendered "
        "rule behind `logic --with-proposals`, marked `?`.",
    )
    naming.add_argument(
        "--report",
        action="store_true",
        help="Write the whole table to reports/naming.md instead of printing a "
        "screen of it. Every row, with its verdict, its evidence and -- where "
        "nothing reaches it -- the routes that were tried.",
    )
    add_exported_root(naming)
    add_archive_root(naming)
    naming.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        resolved = bundle_for(archive, args.version, args.bundle)
        resolved.report()
        source = resolved.source
        assert source is not None
        version = resolved.label or source.short_hash
        rules = load_rules(version, args.exported_root)
    except (GameNotFound, MissingArtefact, FileNotFoundError, OSError) as error:
        return fail(error)

    table = collect.build(version, source.data, rules, fork=args.source)

    if args.write_proposals:
        _write_proposals(table, args.subject)
        return 0

    if args.report:
        path = REPORTS_ROOT / "naming.md"
        path.write_text(report.render(table), encoding="utf-8")
        print(f"{len(table.rows):,} rows -> {path}")
        return 0

    _print_split(table, args.subject)
    return 0


def _write_proposals(table: collect.Table, subject: str | None) -> None:
    """Record every named proposal, and say what was passed over and why.

    The refusals are printed rather than kept: a bare "wrote 110" cannot be
    checked against the split above it, and the whole claim of this pass is that
    the report's count and the files' count are the same number.
    """
    rows = [row for row in table.rows if not subject or row.subject == subject]
    written = persist.persist(rows)
    for named, count in sorted(written.written.items()):
        print(f"{named:<18} {count:>5} written")
    print(
        f"{written.total:,} written, {written.already_there:,} already recorded, "
        f"{written.nameless:,} proposals carry no name, "
        f"{written.unstorable:,} have nowhere to be written down"
    )
    for path in sorted(written.files):
        print(f"  {path}")


def _print_split(table: collect.Table, subject: str | None) -> None:
    """The verdict split per subject, then the first screen of the queue."""
    for counted in table.tallies():
        if subject and counted.subject != subject:
            continue
        bands = " ".join(
            f"{score:.1f}x{count}" for score, count in sorted(counted.bands.items())
        )
        print(
            f"{counted.subject:<18} {counted.total:>5} rows  "
            f"confirmed {counted.confirmed:>4}  proposed {counted.proposed:>4}  "
            f"rejected {counted.rejected:>3}  unreachable {counted.unreachable:>5}"
            + (f"   [{bands}]" if bands else "")
        )

    queue = [
        row
        for row in table.queue()
        if not subject or row.subject == subject
    ]
    print(f"\nreview queue: {len(queue):,}, worst first (impact + 1) x (1 - confidence)")
    for row in queue[:SCREEN]:
        name = row.name or "--"
        print(
            f"  {row.score:6.1f}  {row.confidence:.1f}  names {row.impact:>4}  "
            f"{row.key:<38} {name[:38]}"
        )
