"""``wiki-animations`` -- send the exported animations whose wiki file is older, or missing.

Compares each wiki file named in ``overrides/wiki/animation_files.toml`` and
``shop_cuts.toml`` with the picture the build's export wrote, by SHA-1, and
prints the plan. Nothing is sent without ``--upload``.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.wiki import animation_files


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-animations",
        help="Plan sending the exported animations (NPCs, scenery, coins, shops) whose wiki file "
        "is older or missing, and with --upload send them. Prints the plan and stops otherwise.",
        description=__doc__.splitlines()[0].split(" -- ", 1)[1],
    )
    animation_files.add_arguments(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    return animation_files.run(args.version, args.upload, args.unmapped, args.only)
