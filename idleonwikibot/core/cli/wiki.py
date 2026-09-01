"""``wiki`` -- write the wiki's pages, and check them against a reference export.

Two commands, and they answer the same question from opposite ends. ``wiki``
writes one version's pages under ``exported/<version>/wikitext/``; ``wiki-diff``
reads that output beside a 3.0 export of the same pages and says how many are the
same and why the rest are not.

**The count is the point.** A page that is "close" to the reference is a page
nobody can check, so the comparison reports how many are identical byte for byte,
how many differ only for reasons that belong to the reference itself, and lists
what is left over for a person to judge.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.wiki.compare import Kind, Report, compare_tree
from idleonwikibot.core.wiki.export import WRITERS, export_wikitext
from idleonwikibot.repos.version import Version

#: Differences that belong to the reference rather than to what we render: text
#: it lost, values it truncated, and prose it holds because somebody typed it
#: onto the wiki. A page differing only in these is a page we agree about.
REFERENCE_OWN = frozenset(
    {Kind.PUNCTUATION, Kind.TRUNCATION, Kind.PROSE, Kind.PLACEHOLDER}
)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    write = subcommands.add_parser(
        "wiki", help="Write this version's wiki pages as MediaWiki templates."
    )
    add_version(write)
    write.add_argument("--only", help="Write just this repository's pages.")
    write.add_argument(
        "--strict",
        action="store_true",
        help="Raise on a bad value instead of warning. For verification runs.",
    )
    add_exported_root(write)
    add_common(write)
    add_archive_root(write)
    write.set_defaults(handler=run_wiki)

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
    add_exported_root(diff)
    add_common(diff)
    add_archive_root(diff)
    diff.set_defaults(handler=run_wiki_diff)


def run_wiki(args: argparse.Namespace) -> int:
    try:
        directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        resolved.report()
        print(f"reading {directory}")
        version = Version(resolved.label, args.sections_root, strict=args.strict)
        export = export_wikitext(
            version, args.exported_root / resolved.label, only=args.only
        )
    except (NotExtracted, MissingArtefact, FileNotFoundError, KeyError) as error:
        return fail(error)

    print(f"{export.pages} pages -> {export.root}")
    if export.absent:
        print(f"not in {resolved.label}: {', '.join(sorted(export.absent))}")
    for repository, title in export.unfilable:
        print(f"cannot be a filename: {repository}/{title}")
    if version.warnings:
        print()
        print(version.warning_summary())
    return 0


def run_wiki_diff(args: argparse.Namespace) -> int:
    if not args.reference.is_dir():
        return fail(f"no reference wikitext at {args.reference}")
    try:
        _directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
    except (MissingArtefact, NotExtracted) as error:
        return fail(error)

    ours_root = args.exported_root / resolved.label / "wikitext"
    if not ours_root.is_dir():
        return fail(f"nothing written at {ours_root}; run `wiki` first")

    names = [args.only] if args.only else sorted(WRITERS)
    total = Report()
    for name in names:
        theirs = args.reference / name
        if not theirs.is_dir():
            print(f"{name:16} no reference directory")
            continue
        report = compare_tree(theirs, ours_root / name)
        _print_repository(name, report, args.show)
        _absorb(total, report)

    if len(names) > 1:
        print()
        _print_repository("all", total, 0)
    return 0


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
