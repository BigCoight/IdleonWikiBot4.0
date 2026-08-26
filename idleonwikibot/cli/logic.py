"""``logic`` -- rewrite the game's compiled formulas into something readable.

Without an argument it lists the logic functions; with one it lists that
function's named branches; with two it prints one rewritten rule. ``--markdown``
writes the lot to `exported/<version>/logic/`, which is also the artefact
``logic-diff`` compares -- old bundles cannot be re-fetched, so a version's rules
have to be written out while its bundle is still to hand.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from idleonwikibot.cli.common import fail
from idleonwikibot.extract.source import GameNotFound
from idleonwikibot.logic.markdown import write_all
from idleonwikibot.logic.report import Decipherer
from idleonwikibot.logic.residue import RESIDUE_FILE
from idleonwikibot.paths import EXPORTED_ROOT


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    logic = subcommands.add_parser(
        "logic",
        help="Rewrite the game's compiled formulas into something readable.",
    )
    logic.add_argument(
        "--bundle",
        type=Path,
        help="An N.js to decipher. Omit to read it from the Steam install.",
    )
    logic.add_argument(
        "--version", required=True, help="Version to resolve ids against."
    )
    logic.add_argument("function", nargs="?", help="Logic function, e.g. ArbitraryCode.")
    logic.add_argument("branch", nargs="?", help="One named branch of it.")
    logic.add_argument(
        "--all", action="store_true", help="Rewrite every branch of the function."
    )
    # `--markdown` on its own means "the default directory", and `--markdown DIR`
    # means DIR, so the flag's presence cannot be read off its value: both give
    # None. SUPPRESS leaves the attribute off the namespace entirely when the flag
    # was not passed, which is the only distinction argparse itself can carry.
    # Sniffing `sys.argv` instead -- as this did -- silently never fired for a
    # programmatic `main([...])` call, because that argv belongs to the process.
    logic.add_argument(
        "--markdown",
        nargs="?",
        const=None,
        type=Path,
        metavar="DIR",
        default=argparse.SUPPRESS,
        help="Write every rule to markdown instead of printing. Defaults to "
        "exported/<version>/logic/.",
    )
    logic.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        # An explicit bundle is how an older version gets deciphered: its rules
        # have to be written out while its bundle is still to hand, because
        # `logic-diff` compares the saved rules rather than re-reading a bundle
        # that may no longer exist.
        bundle = args.bundle.read_bytes() if args.bundle else None
        decipherer = Decipherer(args.version, bundle)
    except (GameNotFound, FileNotFoundError, OSError) as error:
        return fail(error)

    if hasattr(args, "markdown"):
        return _write_markdown(args, decipherer)
    if args.function is None:
        return _list_functions(decipherer)
    return _print_branches(args, decipherer)


def _write_markdown(args: argparse.Namespace, decipherer: Decipherer) -> int:
    destination = args.markdown or (EXPORTED_ROOT / args.version / "logic")
    written = write_all(args.version, destination, decipherer)
    print(f"wrote {len(written)} pages to {destination}")
    print(f"  index: {written[0]}")
    flagged = json.loads((destination / RESIDUE_FILE).read_text(encoding="utf-8"))
    # Reported like the extraction run reports its problems: a bad row does not
    # sink the build, but the count is never left silent (decision 41).
    print(f"  engine residue    : {len(flagged)} rules still carry it")
    return 0


def _list_functions(decipherer: Decipherer) -> int:
    rows = decipherer.names()
    for name, count in rows:
        print(f"  {name:34} {count:4} branches")
    print()
    print(
        f"{len(rows)} logic functions, "
        f"{sum(count for _, count in rows)} named branches"
    )
    return 0


def _print_branches(args: argparse.Namespace, decipherer: Decipherer) -> int:
    try:
        if args.branch is None:
            if args.all:
                for item in decipherer.decipher_all(args.function):
                    print(item.render())
                    print()
                return 0
            for branch in decipherer.keys(args.function):
                print(f"  {branch.key:38} {branch.size:7} chars")
            return 0
        print(decipherer.decipher(args.function, args.branch).render())
    except KeyError as error:
        return fail(error)
    return 0
