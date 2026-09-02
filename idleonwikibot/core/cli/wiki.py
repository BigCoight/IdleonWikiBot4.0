"""``wiki`` -- write the wiki's pages, and check them against a reference export.

Four commands. ``wiki`` writes one version's pages under
``exported/<version>/wikitext/``; ``wiki-changes`` writes the two-column
changelog for a pair of builds under the same tree; ``wiki-diff`` reads that
output beside a 3.0 export of the same pages and says how many are the same and
why the rest are not; ``wiki-upload`` puts them on the wiki, and does not
unless it is told to.

**The upload is never the default.** It prints what it would do and stops, and
the run that actually writes says so on the command line. The wiki is public and
an edit is not something anybody undoes in bulk.

**The count is the point.** A page that is "close" to the reference is a page
nobody can check, so the comparison reports how many are identical byte for byte,
how many differ only for reasons that belong to the reference itself, and lists
what is left over for a person to judge.
"""

from __future__ import annotations

import argparse
from difflib import unified_diff
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.store.report import build_changelog
from idleonwikibot.core.wiki import changes, upload
from idleonwikibot.core.wiki.client import Wiki, WikiError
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

    patch = subcommands.add_parser(
        "wiki-changes",
        help="Write a pair of builds' changes as the wiki's two-column page.",
    )
    patch.add_argument("old", nargs="?", help="The earlier build. Default: the pair.")
    patch.add_argument("new", nargs="?", help="The later build.")
    add_exported_root(patch)
    add_common(patch)
    add_archive_root(patch)
    patch.set_defaults(handler=run_wiki_changes)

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

    send = subcommands.add_parser(
        "wiki-upload",
        help="Put the written pages on the wiki. Prints the plan and stops "
        "unless --upload is given.",
    )
    add_version(send)
    send.add_argument(
        "--api",
        required=True,
        help="The wiki's api.php, e.g. https://idleon.wiki/api.php.",
    )
    send.add_argument("--only", help="Just this repository's pages.")
    send.add_argument(
        "--username",
        help=f"The wiki account. Defaults to ${upload.USER_VAR}. The password "
        f"is read from ${upload.PASSWORD_VAR} and is never printed or stored.",
    )
    send.add_argument(
        "--upload",
        action="store_true",
        help="Actually write the pages. Without this nothing is sent.",
    )
    send.add_argument(
        "--diff",
        action="store_true",
        help="Print the full wikitext difference for every page that changes.",
    )
    send.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Stop after this many pages. 0 means all of them.",
    )
    add_exported_root(send)
    add_common(send)
    add_archive_root(send)
    send.set_defaults(handler=run_wiki_upload)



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


def run_wiki_changes(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        old, new = archive.resolve_pair(args.old, args.new)
    except (KeyError, ValueError) as error:
        return fail(error)

    report = build_changelog(old, new)
    root = args.exported_root / new.label / "wikitext" / "_changes"
    written = 0
    for where, text in changes.pages(report.pages()):
        path = root / f"{where}.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        written += 1
    print(f"{old.label} -> {new.label}: {written} pages -> {root}")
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


def _written_pages(root: Path, only: str | None) -> list[tuple[str, str]]:
    """Every page on disk, by the title it goes to the wiki under."""
    found: list[tuple[str, str]] = []
    for folder in sorted(root.iterdir()):
        # A leading underscore marks a directory that is not pages -- the
        # changelog's own tree lives under `_changes/`, and uploading those
        # under their slugs would create pages nobody asked for.
        if folder.name.startswith("_"):
            continue
        if not folder.is_dir() or (only and folder.name != only):
            continue
        for path in sorted(folder.rglob("*.txt")):
            found.append((path.stem, path.read_text(encoding="utf-8")))
    return found


def run_wiki_upload(args: argparse.Namespace) -> int:
    try:
        _directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
    except (MissingArtefact, NotExtracted) as error:
        return fail(error)

    root = args.exported_root / resolved.label / "wikitext"
    if not root.is_dir():
        return fail(f"nothing written at {root}; run `wiki` first")

    pages = _written_pages(root, args.only)
    if args.limit:
        pages = pages[: args.limit]

    wiki = Wiki(args.api)
    run = upload.Run()
    omitted = upload.omitted_pages(root)
    try:
        for title, text in pages:
            why = omitted.get(title, "")
            sent = upload.last_sent(root, title)
            # The wiki is asked about a page only when the answer could change
            # what happens to it. A page that is not for the wiki, and one whose
            # text has not moved since it was last sent, are both settled here.
            current = (
                None
                if why or (sent is not None and sent == upload.wrap(text, resolved.label))
                else wiki.read(title)
            )
            run.plans.append(
                upload.plan_page(
                    title, text, current, resolved.label, sent=sent, omitted=why
                )
            )
    except WikiError as error:
        return fail(error)

    _print_plan(run, args.diff)
    if not args.upload:
        print()
        print("dry run -- nothing was sent. Pass --upload to write these pages.")
        upload.write_manifest(root, resolved.label, run)
        return 0

    username, password = upload.credentials(args.username)
    if not username:
        return fail(f"no wiki account: pass --username or set ${upload.USER_VAR}")
    if not password:
        return fail(f"no wiki password: set ${upload.PASSWORD_VAR}")

    try:
        wiki.log_in(username, password)
        for plan in run.plans:
            if plan.action not in (upload.Action.CREATE, upload.Action.EDIT):
                continue
            wiki.edit(plan.title, plan.text, f"Generated from {resolved.label}")
            upload.record_sent(root, plan.title, plan.text)
            print(f"  {plan.action} {plan.title}")
    except WikiError as error:
        # A failure stops the run rather than carrying on: the next page is not
        # more likely to work, and half an upload is the state nobody can reason
        # about afterwards.
        upload.write_manifest(root, resolved.label, run)
        return fail(error)

    run.uploaded = True
    print(f"written to {upload.write_manifest(root, resolved.label, run)}")
    return 0


def _print_plan(run: upload.Run, show_diff: bool) -> None:
    counted = run.counted()
    for plan in run.plans:
        if plan.action in (upload.Action.SKIP, upload.Action.OMIT):
            continue
        sign = "+" if plan.delta >= 0 else ""
        size = "" if plan.action is upload.Action.REFUSE else f"  {sign}{plan.delta}"
        print(f"{plan.action:8} {plan.title}{size}")
        if plan.action is upload.Action.REFUSE:
            print("         page exists and is not marked as generated -- left alone")
        if show_diff and plan.action is upload.Action.EDIT:
            for line in unified_diff(
                plan.current.splitlines(),
                plan.text.splitlines(),
                "on the wiki",
                "ours",
                lineterm="",
            ):
                print(f"    {line}")
    print()
    print(
        "  ".join(
            f"{count} {action}" for action, count in sorted(counted.items())
        )
        or "nothing to do"
    )
