"""``install-hooks``, ``precommit`` and ``guards``: the commit gate, installed once per clone."""

from __future__ import annotations

import argparse

from idleonwikibot.core.tools import precommit


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    install = subcommands.add_parser(
        "install-hooks", help="Make git run the commit gate (ruff, mypy, guard suite) before every commit.",
    )
    install.set_defaults(handler=run_install)
    guards = subcommands.add_parser("guards", help="Run the guard suite (the static checks, under a minute).")
    guards.set_defaults(handler=run_guards)
    gate = subcommands.add_parser(
        "precommit", help="Run the commit gate on the staged files; the git hook calls this.",
    )
    gate.set_defaults(handler=run_gate)


def run_install(args: argparse.Namespace) -> int:
    precommit.install()
    print(f"git hooks now read {precommit.HOOKS_FOLDER}/")
    return 0


def run_guards(args: argparse.Namespace) -> int:
    return precommit.run_guards()


def run_gate(args: argparse.Namespace) -> int:
    return precommit.run()
