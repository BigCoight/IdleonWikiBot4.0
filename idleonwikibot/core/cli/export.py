"""``export`` and ``validate`` -- build every repository, and check it against 3.0.

The two belong together because they answer the same question from opposite ends:
``export`` produces this version's keyed JSON, ordered JSON and TypeScript, and
``validate`` reads that output back beside a 3.0 export of the same game version
and reports where the two disagree. Every disagreement is meant to be explained
rather than tolerated -- see `docs/architecture.md` for the ones that stand.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import add_common, add_exported_root, fail
from idleonwikibot.core.export.run import export_all
from idleonwikibot.core.export.validate import compare_repo, render
from idleonwikibot.repos.registry import all_repositories
from idleonwikibot.repos.version import Version


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    export = subcommands.add_parser(
        "export", help="Build every repository and write it out as JSON."
    )
    export.add_argument("--version", required=True)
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
    add_exported_root(export)
    add_common(export)
    export.set_defaults(handler=run_export)

    validate = subcommands.add_parser(
        "validate",
        help="Compare the export against a 3.0 export of the same version.",
    )
    validate.add_argument("--version", required=True)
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
    validate.set_defaults(handler=run_validate)


def run_export(args: argparse.Namespace) -> int:
    try:
        version = Version(args.version, args.sections_root, strict=args.strict)
    except FileNotFoundError as error:
        return fail(error)

    root = args.exported_root / args.version
    summary = export_all(
        version, root, only=args.only, typescript=not args.no_typescript
    )
    for repo in summary.built:
        print(f"  {repo.name:26} {repo.rows:5} rows  {repo.keyed:5} keyed")

    print()
    print(f"{len(summary.built)} repositories -> {root}  ({summary.files} files)")
    if summary.absent:
        print(
            f"{len(summary.absent)} not in {args.version}: "
            f"{', '.join(sorted(summary.absent))}"
        )
    if version.warnings:
        print()
        print(version.warning_summary())
    return 0


def run_validate(args: argparse.Namespace) -> int:
    if not args.reference.is_dir():
        return fail(f"no 3.0 export at {args.reference}")
    version = Version(args.version)
    new_root = args.exported_root / args.version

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
