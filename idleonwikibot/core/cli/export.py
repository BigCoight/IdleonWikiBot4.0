"""``export`` and ``validate`` -- build every repository, and check it against 3.0.

The two belong together because they answer the same question from opposite ends:
``export`` produces this version's keyed JSON, ordered JSON and TypeScript, and
``validate`` reads that output back beside a 3.0 export of the same game version
and reports where the two disagree. Every disagreement is meant to be explained
rather than tolerated -- see `docs/architecture.md` for the ones that stand.

**Both take ``--version`` optionally, defaulting to the newest capture**, and
both say which build they chose and which directory they read. They are the two
commands where "``--version`` names a build the archive holds" bends, and the
bend is recorded rather than hidden: their input is ``generated/sections/<v>/``,
and raw
sections are the one thing a capture does **not** hold -- everything else a
capture keeps is derived from them. So the archive resolves the *name*, and the
sections still come off disk. When they are not there, the message names the one
command that rebuilds them from the archived bundle instead of spending several
minutes doing it unasked.

A build from before the renumbering, `O1.81` or `2021-04-02`, is exported
tolerantly unless ``--strict`` is given: a repository that raises on a build
years older than it is recorded and listed, and the rest are still written. A
current build is exported strictly, so a fault stops the run.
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
from idleonwikibot.core.cli.progress import Bar
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.export.run import export_all
from idleonwikibot.core.export.validate import compare_repo, render
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.store.latest import refresh
from idleonwikibot.core.store.sweep import before_renumbering
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.repos.version import Version


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    export = subcommands.add_parser(
        "export", help="Build every repository and write it out as JSON."
    )
    add_version(export)
    export.add_argument("--only", help="Export just this repository, by class name.")
    export.add_argument(
        "--strict",
        action="store_true",
        help="Raise on a bad value instead of warning. For verification runs.",
    )
    export.add_argument(
        "--no-typescript",
        action="store_true",
        help="Write only JSON, skipping the TypeScript interfaces and data.",
    )
    export.add_argument(
        "--latest",
        action="store_true",
        help="Mirror the exported build onto exported/latest/ afterwards, as `update` does.",
    )
    add_exported_root(export)
    add_common(export)
    add_archive_root(export)
    export.set_defaults(handler=run_export)

    validate = subcommands.add_parser(
        "validate",
        help="Compare the export against a 3.0 export of the same version.",
    )
    add_version(validate)
    validate.add_argument(
        "--reference",
        type=Path,
        required=True,
        help="A 3.0 `exported/` directory built from the same game version.",
    )
    add_exported_root(validate)
    validate.add_argument(
        "--strict", action="store_true", help="Exit non-zero if anything differs."
    )
    add_common(validate)
    add_archive_root(validate)
    validate.set_defaults(handler=run_validate)


def run_export(args: argparse.Namespace) -> int:
    try:
        directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        resolved.report()
        print(f"reading {directory}")
        version = Version(resolved.label, args.sections_root, strict=args.strict)
    except (NotExtracted, MissingArtefact, FileNotFoundError) as error:
        return fail(error)

    args.version = resolved.label
    root = args.exported_root / resolved.label
    # A real denominator: `all_repositories()` is a list, so the total is known
    # before the first one is built.
    bar = Bar("repositories", total=0)
    summary = export_all(
        version,
        root,
        only=args.only,
        typescript=not args.no_typescript,
        progress=lambda done, total, name: _tick(bar, done, total, name),
        tolerant=before_renumbering(resolved.label) and not args.strict,
    )
    bar.finish()
    print()
    print(f"{len(summary.built)} repositories -> {root}  ({summary.files} files)")
    if summary.index:
        print(
            f"search index: {summary.index['hits']} values "
            f"({summary.index['sections']} sections, "
            f"{summary.index['repositories']} repositories, "
            f"rules {'in' if summary.index['rules'] else 'not yet written'}, "
            f"handlers {'in' if summary.index['handlers'] else 'not yet written'})"
        )
    if summary.failed:
        print(f"{len(summary.failed)} failed on {args.version}:")
        for name, reason in sorted(summary.failed.items()):
            print(f"  {name}: {reason}")
    if summary.absent:
        print(
            f"{len(summary.absent)} not in {args.version}: "
            f"{', '.join(sorted(summary.absent))}"
        )
    if args.latest:
        print(f"mirrored to latest: {refresh(args.exported_root, resolved.label)} files")
    if version.warnings:
        print()
        print(version.warning_summary())
    return 0


def _tick(bar: Bar, done: int, total: int, name: str) -> None:
    """Advance the bar, taking the total from the first call.

    The bar is built before the total is known because the caller owns the
    iteration; the first callback supplies it. Set rather than guessed -- a bar
    that invented its own total would be a lie about the one thing a reader is
    watching it for.
    """
    bar.total = total
    bar.done = done - 1
    bar.step(name)


def run_validate(args: argparse.Namespace) -> int:
    if not args.reference.is_dir():
        return fail(f"no 3.0 export at {args.reference}")
    try:
        directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        resolved.report()
        print(f"reading {directory}")
    except (NotExtracted, MissingArtefact) as error:
        return fail(error)
    version = Version(resolved.label, args.sections_root)
    new_root = args.exported_root / resolved.label

    results = []
    for repo_class in all_repositories():
        if not repo_class(version).sections_present():
            continue
        repo_class.load(version)
        results.append(
            compare_repo(
                repo_class.__name__, repo_class.category, args.reference, new_root
            )
        )
    print(render(results))
    differing = [r for r in results if r.status == "differs"]
    return 1 if (args.strict and differing) else 0
