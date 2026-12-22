"""``promote-overlay`` -- move a merged branch's builds into the shared folder, so ``update`` reruns none of them."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Protocol

from idleonwikibot import paths
from idleonwikibot.core.cli.common import add_archive_root, fail
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.overlay_promotion import Overlay, builds_in
from idleonwikibot.core.store.update import steps_of


class _Commands(Protocol):
    """The command list a parser is added to."""

    def add_parser(self, name: str, *, help: str) -> argparse.ArgumentParser: ...


def add_parser(subcommands: _Commands) -> None:
    command = subcommands.add_parser(
        "promote-overlay",
        help="Move the steps a merged branch already ran on a build from its overlay into the shared folder, "
        "where the code that ran them is this checkout's. Run on the main checkout, after the merge.",
    )
    command.add_argument("branch", help="The merged branch.")
    command.add_argument("--version", help="Which build. Omit for every build the overlay holds a run of.")
    command.add_argument("--dry-run", action="store_true", help="Say what would move, and move nothing.")
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if paths.OVERLAY_ROOT is not None:
        return fail("run promote-overlay on the main checkout: a worktree's code is its own branch's")
    branch: str = args.branch
    version: str | None = args.version
    dry_run: bool = args.dry_run
    archive_root: Path = args.archive_root
    root = paths.SHARED_GENERATED_ROOT / paths.BRANCHES / branch.replace("/", "-")
    builds = [one for one in builds_in(root) if version in (None, one)]
    if not builds:
        return fail(f"{root} holds no run of {version or 'any build'}")
    archive = Archive(archive_root)
    for label in builds:
        try:
            steps = steps_of(archive, label, paths.SECTIONS_ROOT, paths.EXPORTED_ROOT)
        except LookupError as error:
            return fail(error)
        found = Overlay(root, paths.SHARED_GENERATED_ROOT, label, steps).promote(dry_run)
        print(f"{label}: {'would take' if dry_run else 'took'} {', '.join(found.taken) or 'nothing'}")
        for name, why in found.left.items():
            print(f"  left {name}: {why}")
        if not dry_run and found.remaining:
            print(f"  {found.remaining} file(s) of the build stay in the overlay")
        if found.taken and not dry_run:
            print(f"  next: update --version {label}, which runs only what was left and writes latest/")
    return 0
