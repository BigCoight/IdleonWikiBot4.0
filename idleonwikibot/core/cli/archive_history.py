"""``archive history`` -- add every capture the history files lack.

A capture filed from now on is added to ``exported/history/`` the day it is filed.
This adds the captures filed before that, from each one's archived bundle, read
once for every subject, from both archives: `archive-old/` first, where this
checkout has it, then `archive/`. A record already held is never re-derived. See
:mod:`core.store.history`.
"""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from idleonwikibot.core.cli.common import add_archive_root
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.history import Filled, fill, folder
from idleonwikibot.paths import EXPORTED_ROOT, OLD_ARCHIVE_ROOT


def add_history(inner: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    history = inner.add_parser(
        "history",
        help="Add every capture the history files lack, from its bundle.",
    )
    add_archive_root(history)
    history.add_argument(
        "--old-archive-root",
        type=Path,
        default=OLD_ARCHIVE_ROOT,
        help="The archive of the builds before the renumbering, read first. "
        "Skipped where it does not exist.",
    )
    history.add_argument(
        "--exported-root",
        type=Path,
        default=EXPORTED_ROOT,
        help="The exported/ tree whose history/ folder is filled.",
    )
    history.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Bundles read at once. Each takes fifteen seconds or more.",
    )
    history.set_defaults(handler=run_history)


def run_history(args: argparse.Namespace) -> int:
    def each(one: Filled) -> None:
        print(f"  {one.label:<12} {one.outcome}", flush=True)

    archives = [Archive(args.archive_root)]
    if args.old_archive_root.is_dir():
        archives.insert(0, Archive(args.old_archive_root))
    root = folder(args.exported_root)
    done = fill(root, archives, args.workers, each)
    counts = Counter(one.outcome.split(":")[0] for one in done)
    print("  " + ", ".join(f"{n} {outcome}" for outcome, n in sorted(counts.items())))
    print(f"  -> {root}")
    return 1 if counts.get("failed") else 0
