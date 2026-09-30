"""``archive event-shop`` -- write each capture's event shop edition.

A capture filed from now on carries its edition (``event_shop.json``) from the
day it is filed. This fills the record in once for the captures filed before
that, from each one's archived bundle, and leaves every capture that has a
record untouched: a record is written once and never re-derived. See
:mod:`core.store.event_shop`.
"""

from __future__ import annotations

import argparse
from collections import Counter

from idleonwikibot.core.cli.common import add_archive_root
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.event_shop import fill


def add_event_shop(inner: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    shop = inner.add_parser(
        "event-shop",
        help="Write the event shop edition of every capture that has none, from its bundle.",
    )
    add_archive_root(shop)
    shop.set_defaults(handler=run_event_shop)


def run_event_shop(args: argparse.Namespace) -> int:
    done = fill(Archive(args.archive_root))
    for one in done:
        print(f"  {one.label:<10} {one.outcome}")
    counts = Counter(one.outcome.split(":")[0] for one in done)
    print("  " + ", ".join(f"{count} {outcome}" for outcome, count in sorted(counts.items())))
    return 1 if counts.get("failed") else 0
