"""``wiki-diff`` -- read the written pages beside a 3.0 export of the same pages and say how many are the same and why the rest are not.

**The count is the point.** A page that is "close" to the reference is a page
nobody can check, so the comparison reports how many are identical byte for byte,
how many differ only for reasons that belong to the reference itself, and lists
what is left over for a person to judge.
"""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import settle
from idleonwikibot.core.wiki.compare import Difference, Kind, Report, compare_tree
from idleonwikibot.core.wiki.export import WRITERS
from idleonwikibot.core.wiki.trees import Tree, folder_of

#: Differences that belong to the reference rather than to what this project
#: renders: text it lost, values it truncated, and prose it holds because
#: somebody typed it onto the wiki. A page differing only in these is a page the
#: two agree about.
REFERENCE_OWN = frozenset(
    {Kind.PUNCTUATION, Kind.TRUNCATION, Kind.PROSE, Kind.PLACEHOLDER}
)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    diff = subcommands.add_parser(
        "wiki-diff",
        help="Compare written pages against a 3.0 wikitext export.",
    )
    add_version(diff)
    diff.add_argument(
        "--reference",
        type=Path,
        required=True,
        help="A 3.0 `exported/wikitext/` directory.",
    )
    diff.add_argument("--only", help="Compare just this repository's pages.")
    diff.add_argument(
        "--show",
        type=int,
        default=0,
        help="Print this many unexplained differences per repository.",
    )
    diff.add_argument(
        "--settle",
        action="store_true",
        help=(
            "For every line the comparison leaves unclassified, ask the archive "
            "which side is right: a value that moved between two builds we hold "
            "is the game's, one that never moved is left for a person. Reads "
            "every capture, so it takes minutes."
        ),
    )
    add_exported_root(diff)
    add_common(diff)
    add_archive_root(diff)
    diff.set_defaults(handler=run_wiki_diff)


def run_wiki_diff(args: argparse.Namespace) -> int:
    if not args.reference.is_dir():
        return fail(f"no reference wikitext at {args.reference}")
    try:
        _directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
    except (MissingArtefact, NotExtracted) as error:
        return fail(error)

    ours_root = generated_files.place(folder_of(args.exported_root / resolved.label, Tree.REPO))
    if not ours_root.is_dir():
        return fail(f"nothing written at {ours_root}; run `wiki` first")

    names = [args.only] if args.only else sorted(WRITERS)
    total = Report()
    reports: dict[str, list[Difference]] = {}
    for name in names:
        theirs = args.reference / name
        if not theirs.is_dir():
            print(f"{name:16} no reference directory")
            continue
        report = compare_tree(theirs, ours_root / name)
        _print_repository(name, report, args.show)
        reports[name] = report.differences
        _absorb(total, report)

    if len(names) > 1:
        print()
        _print_repository("all", total, 0)
    if args.settle:
        _print_settled(reports, Archive(args.archive_root))
    return 0


def _print_settled(
    reports: dict[str, list[Difference]], archive: Archive
) -> None:
    """Ask the archive which side is right, for every unclassified line.

    Oldest build first, which is what makes the run of values a history.
    """
    builds = [one.stated for one in archive.in_build_order() if one.stated]
    print()
    print(f"settling against {len(builds)} build(s) in the archive")
    found = settle.settle(
        reports, builds, progress=lambda label: print(f"  {label} ...", flush=True)
    )
    print()
    total: Counter[str] = Counter()
    for name in sorted(found):
        one = found[name]
        if not one.verdicts:
            continue
        print(one.render())
        total.update(one.by_verdict())
    print()
    print(f"all{'':14}{sum(total.values()):6} unclassified line(s)")
    for verdict in (settle.MOVED, settle.UNMOVED, settle.UNREACHED):
        if total[verdict]:
            print(f"{'':17}{total[verdict]:6}  {verdict}")


def _absorb(total: Report, one: Report) -> None:
    total.identical += one.identical
    total.differing += one.differing
    total.missing += one.missing
    total.added += one.added
    total.differences += one.differences


def _print_repository(name: str, report: Report, show: int) -> None:
    agreed = report.explained(REFERENCE_OWN)
    print(
        f"{name:16} {report.shared:5} shared  "
        f"{len(report.identical):5} identical  "
        f"{len(agreed):5} agree once the reference's own damage is set aside  "
        f"{len(report.added):4} new  {len(report.missing):4} missing"
    )
    pages = report.pages_by_kind()
    for kind, count in report.by_kind().most_common():
        print(f"{'':18}{count:6} lines  {len(pages[kind]):4} pages  {kind}")
    if not show:
        return
    unexplained = [one for one in report.differences if one.kind is Kind.VALUE]
    for one in unexplained[:show]:
        print(f"{'':18}{one.page}")
        print(f"{'':20}reference: {one.reference[:150]}")
        print(f"{'':20}ours     : {one.ours[:150]}")
