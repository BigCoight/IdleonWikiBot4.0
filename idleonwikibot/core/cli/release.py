"""``release`` -- assign the next version number from the fragments in `changes/`.

A worker never picks a number: it declares a level in a fragment, and the number
is assigned here, on `main`, after the merge. That is collision-proof by
construction rather than by locking -- work happens in parallel, but merging into
`main` is a queue of one (decision 95).
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.store.release import ReleaseError, release


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    versions = subcommands.add_parser(
        "release",
        help="Assign the next version number from the fragments in changes/.",
    )
    versions.add_argument(
        "--no-commit",
        action="store_true",
        help="Write the files but do not commit, and do not require a clean tree.",
    )
    versions.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        result = release(commit=not args.no_commit)
    except ReleaseError as error:
        return fail(error)
    print(result.render())
    return 0
