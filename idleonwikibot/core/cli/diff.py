"""The four comparisons, as four standalone commands.

``sections-diff`` reads the extraction manifests, ``assets-diff`` the asset
catalogue, ``logic-diff`` the saved rules and ``data-diff`` the keyed export --
four sources, one shape (`diff.Comparison`). They are gathered here rather than
beside the stage each one reads, because what they have in common is the
question, not the input.

Every one of them takes ``--strict``, which turns "something changed" into a
non-zero exit. That is what makes them usable from a script on patch day rather
than only by eye.
"""

from __future__ import annotations

import argparse
import sys

from idleonwikibot.core.cli.common import add_common, add_exported_root, fail
from idleonwikibot.core.diff.assets import diff_asset_versions
from idleonwikibot.core.diff.data import diff_exports
from idleonwikibot.core.diff.logic import diff_logic_versions
from idleonwikibot.core.diff.sections import diff_versions


def _add_pair(parser: argparse.ArgumentParser) -> None:
    """Both versions, in the order they are compared."""
    parser.add_argument("old", help="The earlier version.")
    parser.add_argument("new", help="The later version.")


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    """Register all four, in the order `--help` should list them."""
    _add_sections_diff(subcommands)
    _add_assets_diff(subcommands)
    _add_logic_diff(subcommands)
    _add_data_diff(subcommands)


def _add_sections_diff(
    subcommands: argparse._SubParsersAction[argparse.ArgumentParser],
) -> None:
    sections_diff = subcommands.add_parser(
        "sections-diff",
        help="Show which sections appeared, vanished or broke between two versions.",
    )
    _add_pair(sections_diff)
    sections_diff.add_argument(
        "--size-threshold",
        type=int,
        default=0,
        help="Only report entry-count changes larger than this.",
    )
    sections_diff.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero when anything appeared, vanished or broke.",
    )
    add_common(sections_diff)
    sections_diff.set_defaults(handler=run_sections)


def _add_assets_diff(
    subcommands: argparse._SubParsersAction[argparse.ArgumentParser],
) -> None:
    assets_diff = subcommands.add_parser(
        "assets-diff",
        help="Show which art a patch added, removed or redrew.",
    )
    _add_pair(assets_diff)
    assets_diff.add_argument(
        "--limit", type=int, default=40, help="Rows to list per section."
    )
    assets_diff.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero when art appeared, vanished or was redrawn.",
    )
    add_exported_root(assets_diff)
    add_common(assets_diff)
    assets_diff.set_defaults(handler=run_assets)


def _add_logic_diff(
    subcommands: argparse._SubParsersAction[argparse.ArgumentParser],
) -> None:
    logic_diff = subcommands.add_parser(
        "logic-diff",
        help="Show which of the game's rules changed between two versions.",
    )
    _add_pair(logic_diff)
    logic_diff.add_argument(
        "--limit", type=int, default=30, help="Rules to list per section."
    )
    logic_diff.add_argument(
        "--context", type=int, default=2, help="Lines of context around a change."
    )
    logic_diff.add_argument(
        "--names-only", action="store_true", help="List rule names only."
    )
    logic_diff.add_argument(
        "--full",
        action="store_true",
        help="Also print the whole rewritten formula either side of the change.",
    )
    logic_diff.add_argument(
        "--strict", action="store_true", help="Exit non-zero when a rule changed."
    )
    add_exported_root(logic_diff)
    add_common(logic_diff)
    logic_diff.set_defaults(handler=run_logic)


def _add_data_diff(
    subcommands: argparse._SubParsersAction[argparse.ArgumentParser],
) -> None:
    data_diff = subcommands.add_parser(
        "data-diff",
        help="Show which rows and fields changed between two versions' exports.",
    )
    _add_pair(data_diff)
    data_diff.add_argument("--only", help="Limit to repositories matching this.")
    data_diff.add_argument(
        "--limit", type=int, default=20, help="Rows to list per repository."
    )
    data_diff.add_argument(
        "--names-only", action="store_true", help="List rows without the field values."
    )
    data_diff.add_argument(
        "--strict", action="store_true", help="Exit non-zero when any row changed."
    )
    add_exported_root(data_diff)
    add_common(data_diff)
    data_diff.set_defaults(handler=run_data)


def run_sections(args: argparse.Namespace) -> int:
    try:
        result = diff_versions(
            args.old, args.new, args.sections_root, args.size_threshold
        )
    except FileNotFoundError as error:
        return fail(error)
    print(result.render())
    return 1 if args.strict and result.needs_attention else 0


def run_assets(args: argparse.Namespace) -> int:
    try:
        result = diff_asset_versions(
            args.old, args.new, args.sections_root, args.exported_root
        )
    except FileNotFoundError as error:
        return fail(error)
    print(result.render(args.limit))
    return 1 if args.strict and result.needs_attention else 0


def run_logic(args: argparse.Namespace) -> int:
    try:
        result = diff_logic_versions(args.old, args.new, args.exported_root)
    except FileNotFoundError as error:
        return fail(error)
    print(
        result.render(
            args.limit,
            args.context,
            bodies=not args.names_only,
            full=args.full,
            # Asked at the moment of printing, because this is the one caller
            # that knows: piped into a file, escape codes are noise; in a
            # terminal, they are the only way a mark can be seen at all.
            colour=sys.stdout.isatty(),
        )
    )
    return 1 if args.strict and result.needs_attention else 0


def run_data(args: argparse.Namespace) -> int:
    try:
        result = diff_exports(args.old, args.new, args.exported_root, args.only)
    except FileNotFoundError as error:
        return fail(error)
    print(result.render(args.limit, fields=not args.names_only))
    return 1 if args.strict and result.needs_attention else 0
