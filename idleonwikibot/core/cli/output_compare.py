"""``output-compare`` -- prove a restructure: one commit's export and data pages against another's.

Builds each commit in a detached worktree of its own (``core/tools/checks/output_compare.py``),
keeps its output under ``generated/compare/<hash>/<build>/``, and lists every exported file
and data page that differs. Nothing is written into the main checkout's export. Exits 1 on a
difference.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.tools.checks import output_compare
from idleonwikibot.paths import ARCHIVE_ROOT


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "output-compare",
        help="Build a commit's export and wiki-data pages beside another commit's and list "
        "every file that differs. Writes only under the scratch folder.",
    )
    command.add_argument("after", help="The commit, branch or tag to prove.")
    command.add_argument("--before", default="main", help="The commit to compare against. Default main.")
    command.add_argument("--version", help="Which build. Omit to use the newest capture.")
    command.add_argument("--scratch", type=Path, default=output_compare.SCRATCH,
                         help="Where each commit's output is kept and reused.")
    command.add_argument("--facts", action="store_true",
                         help="Read the build's code facts as each commit declares them first, for a change to "
                         "facts/ or core/extract: from their histories where they hold the declaration, the "
                         "bundle only for the rest (`extract --facts-only --from-history`).")
    command.add_argument("--subject",
                         help="Build only the pages whose title names this (as `wiki-data --only`) and no "
                         "export: a subject's own proof in a minute. Omit for every page and the export.")
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    version = args.version or Archive(ARCHIVE_ROOT).last(1)[0].label
    try:
        before, after = output_compare.built_both(args.before, args.after, version, args.scratch, args.facts, args.subject)
    except RuntimeError as error:
        return fail(error)
    found = output_compare.compare(before, after)
    print(f"{args.before} ({before.parent.name[:12]}) against {args.after} ({after.parent.name[:12]}), build {version}")
    if not found:
        print(f"identical: {'wiki pages naming ' + args.subject if args.subject else ', '.join(output_compare.COMPARED)}")
        return 0
    for line in found.lines():
        print(line)
    print(f"{len(found.only_before)} only before, {len(found.only_after)} only after, {len(found.changed)} changed")
    return 1
