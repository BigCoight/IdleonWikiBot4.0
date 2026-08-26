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
import sys
from pathlib import Path

from store.archive import ARCHIVE_ROOT

#: Where ``extract`` writes one directory of JSON per version, and where every
#: later stage reads its input from.
SECTIONS_ROOT = Path(__file__).resolve().parent.parent / "sections"

#: Where ``export`` and ``logic --markdown`` write, and the four diffs read.
EXPORTED_ROOT = Path(__file__).resolve().parent.parent / "exported"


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


def fail(error: object) -> int:
    """Report an expected failure the way every command reports it.

    Returns 2 -- the code for "the arguments parsed, but what they named is not
    there". A handler writes ``return fail(error)``, so the message and the exit
    code cannot drift apart between commands, which is what happened while each
    of them spelled this out itself.
    """
    print(f"error: {error}", file=sys.stderr)
    return 2
