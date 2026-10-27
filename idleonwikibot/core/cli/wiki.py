"""``wiki`` -- write one version's pages as MediaWiki templates, under ``exported/<version>/wikitext/``."""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki.export import export_wikitext
from idleonwikibot.repos._core.version import Version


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

    print(f"{export.pages} pages -> {export.pages_root}")
    if export.absent:
        print(f"not in {resolved.label}: {', '.join(sorted(export.absent))}")
    for repository, title in export.unfilable:
        print(f"cannot be a filename: {repository}/{title}")
    if version.warnings:
        print()
        print(version.warning_summary())
    return 0
