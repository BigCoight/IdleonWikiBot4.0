"""Arguments and error reporting that every command shares.

Three data roots and one error format recur across sixteen commands. Declared
once, they cannot drift. Before this module existed they had: ``--exported-root``
carried three different help strings depending on which command declared it, and
each of the twenty-odd handlers printed its own ``error:`` line and picked its own
exit code by hand.

The roots are *defaults*, not constants the code reaches for. A handler is always
given ``args.sections_root``, never ``SECTIONS_ROOT``, so a run pointed at another
directory stays pointed there all the way down.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import API_VAR, DEFAULT_API
from idleonwikibot.paths import ARCHIVE_ROOT, EXPORTED_ROOT, SECTIONS_ROOT


def add_common(parser: argparse.ArgumentParser) -> None:
    """Add ``--sections-root`` -- every stage after extraction reads it."""
    parser.add_argument(
        "--sections-root",
        type=Path,
        default=SECTIONS_ROOT,
        help="Directory holding one subdirectory of extracted JSON per version.",
    )


def add_exported_root(parser: argparse.ArgumentParser) -> None:
    """Add ``--exported-root``, for commands that read or write the export."""
    parser.add_argument(
        "--exported-root",
        type=Path,
        default=EXPORTED_ROOT,
        help="Directory holding one subdirectory of exported JSON per version.",
    )


def add_archive_root(parser: argparse.ArgumentParser) -> None:
    """Add ``--archive-root``, for commands that read or fill the archive."""
    parser.add_argument(
        "--archive-root",
        type=Path,
        default=ARCHIVE_ROOT,
        help="The version archive. Holds one directory per capture, plus the "
        "content-addressed image store.",
    )


def add_api(parser: argparse.ArgumentParser) -> None:
    """Add ``--api``, for the three commands that talk to a wiki.

    Optional, because there is one wiki and every one of them talks to it. The
    default is resolved by :func:`api_for` rather than by argparse, so that
    ``docs/commands.md`` says the same thing on every machine -- an environment
    variable baked into the generated page would be a default nobody else has.
    """
    parser.add_argument(
        "--api",
        help=f"The wiki's api.php. Defaults to ${API_VAR}, then to "
        f"{DEFAULT_API}.",
    )


def api_for(given: str | None) -> str:
    """Which wiki this run talks to, said out loud by the caller.

    Three answers in the order they win: what the run named, what the
    environment names, and the one wiki this project is about.
    """
    return given or os.environ.get(API_VAR) or DEFAULT_API


def fail(error: object) -> int:
    """Report an expected failure the way every command reports it.

    Returns 2 -- the code for "the arguments parsed, but what they named is not
    there". A handler writes ``return fail(error)``, so the message and the exit
    code cannot drift apart between commands, which is what happened while each
    of them spelled this out itself.
    """
    print(f"error: {error}", file=sys.stderr)
    return 2
