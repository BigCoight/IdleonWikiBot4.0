"""``facts-history`` -- run every fact on every archived build, and list changes.

Writes one history per fact under ``generated/facts/history/``, which the app's
``/facts`` page reads: what each build read or why it refused, and each build
whose value differs from the last build that read. Only what is missing is
read -- a fact whose declaration changed, a build not seen before -- so a
second run after editing one fact takes the time of that fact.

A first run parses every archived bundle once: 54 builds in about 28 minutes,
as many at once as cores and free memory allow (about 2.4 GB a build).
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli import progress
from idleonwikibot.core.cli.common import add_archive_root, fail
from idleonwikibot.core.extract.fact_history import HISTORY_ROOT, History, update
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.facts._core.registry import all_facts, fact_named

#: What a run reports. The histories are written as the last build is merged,
#: so reading the builds is the whole of the wait.
STAGES = ("reading the builds",)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "facts-history",
        help="Run every fact on every archived build; list refusals and changed values.",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    command.add_argument("--only", nargs="+", default=(), help="Only these facts, by name.")
    command.add_argument(
        "--workers",
        type=int,
        default=0,
        help="Builds read at once (about 2.4 GB each). 0 (the default) uses the cores and free memory there are.",
    )
    command.add_argument("--again", action="store_true", help="Read every build again, whatever is held.")
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        facts = tuple(fact_named(one) for one in args.only) if args.only else all_facts()
    except KeyError as error:
        return fail(error)
    progress.stages(*STAGES)
    archive = Archive(args.archive_root)
    builds = [(one.label, one.sha256) for one in archive.in_build_order() if archive.has_bundle(one.sha256)]
    progress.stage(STAGES[0])
    histories = update(
        facts,
        builds,
        args.workers or None,
        HISTORY_ROOT,
        args.again,
        count=progress.counter("builds"),
        archive_root=args.archive_root,
    )
    print(summary(histories, len(builds)))
    print(f"Written to {HISTORY_ROOT}")
    return 0


def summary(histories: list[History], builds: int) -> str:
    """One line per fact that lost a build or changed value."""
    lines = [f"{len(histories)} facts over {builds} builds:"]
    for one in histories:
        lost, changes = one.lost(), one.changes()
        if not lost and not changes:
            continue
        parts = []
        if lost:
            parts.append(f"refuses {len(lost)} build(s) after reading, first {lost[0]}")
        if changes:
            parts.append("changed in " + ", ".join(after for _before, after in changes))
        lines.append(f"  {one.name}: " + "; ".join(parts))
    return "\n".join(lines)
