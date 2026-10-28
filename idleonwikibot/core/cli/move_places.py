"""``move-places`` -- move repositories, models, subjects and facts to ``<layer>/<area>/<system>/``."""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.tools.move_places import plan as planning
from idleonwikibot.core.tools.move_places import rewrite
from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "move-places",
        help="List, or with --apply make, the moves that put every repository, model and "
        "subject module under its place in places.toml, rewriting every name of their paths.",
    )
    command.add_argument("--area", help="Only the moves into this area (World 5, Items, ...; _core for _core).")
    command.add_argument("--layer", choices=planning.LAYERS, help="Only the moves of this layer.")
    command.add_argument("--apply", action="store_true", help="Move the files and rewrite their names. Default list only.")
    command.add_argument("--reads", type=Path,
                         help="Instead, rewrite this reads trace (_reads.json) to where each module now is.")
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.reads is not None:
        lost = rewrite.rewrite_reads(args.reads, REPO_ROOT)
        for name in sorted(set(lost)):
            print(f"not found: {name}")
        return 1 if lost else 0
    moves = planning.plan(PACKAGE_ROOT, args.area, args.layer)
    for one in moves:
        print(f"{one.old} -> {one.new}")
    print(f"{len(moves)} moves")
    if args.apply and moves:
        changed = rewrite.apply(moves, REPO_ROOT)
        print(f"{len(changed)} files rewritten")
    return 0
