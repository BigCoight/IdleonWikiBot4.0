"""``update-report`` -- write the update report for a build already captured.

``update`` writes ``update_report.json`` as its last stage and stops at
"already captured" for a build it has captured. This writes the same report for
that build without capturing again: it reads the build's ``not_yet_read.json``
(``update`` and ``not-yet-read`` write it), compares the build against the one
before it as ``update`` does, and writes the report beside the export.

**Which repositories failed to build is not kept after the capture**, so the
report lists none and says so. Where the previous build's export holds no
``problems.json``, every problem of this build is listed as new, and the report
says that too.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.coverage import not_yet_read
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.build_comparison import compare_builds
from idleonwikibot.core.store.update_report import build_report, write_report


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "update-report",
        help="Write the update report for a build already captured.",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    command.add_argument("--version", required=True, help="The captured build, e.g. 1.22.")
    command.add_argument(
        "--at-the-time",
        action="store_true",
        help="Compare the two builds as they were captured, without re-deriving the earlier one.",
    )
    add_exported_root(command)
    add_archive_root(command)
    add_common(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        archive.by_label(args.version)
        lists = not_yet_read.load(args.version, args.exported_root)
        changelog, no_changelog = compare_builds(
            archive, args.version, args.at_the_time, lambda step: print(f"  {step} ...", flush=True)
        )
    except (MissingArtefact, FileNotFoundError, KeyError) as error:
        return fail(error)
    report = build_report(
        args.version,
        args.sections_root,
        args.exported_root,
        lists,
        failed_repositories={},
        changelog=changelog,
        no_changelog=no_changelog,
    )
    report.failed_unknown = True
    path = write_report(report, args.exported_root)
    print(f"update report: {path} (in the app: /report?version={args.version})")
    print(
        f"  what broke : {len(report.refused_facts)} refused fact(s), "
        f"{len(report.new_problems)} repositor(ies) with new problems"
        + ("" if report.problems_compared else f"; {report.previous} has no problems.json, so all are listed")
    )
    return 0
