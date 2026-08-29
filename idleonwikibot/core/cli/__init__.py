"""Command line entry point.

3.0 was driven by editing ``main.py``, ``compare.py`` and ``testing.py`` by hand
before each run, which meant the version numbers lived in source control history
rather than in the command you typed. Here everything is an argument.

The bundle is read straight out of the Steam install by default, so there is no
copy-it-out-of-the-asar step. 3.0 needed the file extracted by hand, dropped in the
project root, and run through prettier first.

On patch day there is one command, ``update``: it reads the installed build, runs
the whole pipeline over it, files the result in the archive, and prints what
changed since the last capture. Everything else is that flow taken apart.

One module per command, and registration is an explicit list rather than another
walk of the package. The repositories are discovered because there are 68 of them
and they are data; there are sixteen commands and they are code, and the order
they appear in ``--help`` is a decision rather than an alphabetisation.

Examples::

    python -m idleonwikibot update --label 1.20           # patch day, start to finish
    python -m idleonwikibot archive list                  # what has been captured
    python -m idleonwikibot changelog                     # re-read the last two captures
    python -m idleonwikibot images --version 1.20         # the art, under readable names
    python -m idleonwikibot release                       # assign the next version number

    python -m idleonwikibot game                          # what is installed
    python -m idleonwikibot extract --version 1.19        # read from the Steam install
    python -m idleonwikibot extract N.js --version 1.19   # or from an explicit file
    python -m idleonwikibot export --version 1.19         # models -> exported/
    python -m idleonwikibot sections --version 1.19 --failed
    python -m idleonwikibot sections-diff 1.18 1.19        # what the bundle gained
    python -m idleonwikibot data-diff 1.18 1.19            # which rows and fields moved
    python -m idleonwikibot logic-diff 1.18 1.19           # which rules changed
    python -m idleonwikibot assets-diff 1.18 1.19          # what art changed
    python -m idleonwikibot logic --version 1.19                          # what logic exists
    python -m idleonwikibot logic --version 1.19 ArbitraryCode             # its branches
    python -m idleonwikibot logic --version 1.19 ArbitraryCode CrystalSpawn
    python -m idleonwikibot logic --version 1.19 --markdown   # -> exported/1.19/logic/
    python -m idleonwikibot app                               # the changelog, rules and data, in a browser
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli import (
    app,
    archive,
    changelog,
    diff,
    export,
    extract,
    game,
    images,
    logic,
    recover,
    release,
    sections,
    sprites,
    sweep,
    update,
)
from idleonwikibot.paths import EXPORTED_ROOT, SECTIONS_ROOT

#: Every command module, in the order its commands should appear in ``--help``:
#: the pipeline first, then the comparisons, then patch day. A module registers
#: one command or a family of them, and sets its own handler, so nothing here
#: has to know how many commands each one carries.
COMMAND_MODULES = (
    extract,
    export,
    logic,
    sections,
    diff,
    game,
    app,
    update,
    archive,
    changelog,
    images,
    sprites,
    recover,
    sweep,
    release,
)

__all__ = ["EXPORTED_ROOT", "SECTIONS_ROOT", "build_parser", "main"]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="idleonwikibot",
        description="Extract Legends of Idleon game data from the shipped bundle.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)
    for module in COMMAND_MODULES:
        module.add_parser(subcommands)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    handler = args.handler
    assert callable(handler)
    return int(handler(args))
