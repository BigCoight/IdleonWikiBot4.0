"""``new-fact`` -- draft a fact no shape fits, from one string in the code.

Writes the fact's declaration with its model and a one-row repository, and a
test holding the code it read; :mod:`core.tools.new_fact` says what the draft
reads and why a string held twice is refused. Nothing is overwritten.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import add_archive_root, fail
from idleonwikibot.core.cli.resolve import add_version, resolve
from idleonwikibot.core.extract.early_output import is_early, normalise
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.tools import new_fact
from idleonwikibot.paths import REPO_ROOT


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "new-fact",
        help="Write a fact's declaration, model, one-row repository and test, from a string in the code.",
    )
    command.add_argument("name", help="The fact's name, e.g. killroy_shop_limits: lower case, digits and _.")
    command.add_argument(
        "--string",
        required=True,
        help="A string literal the code holds exactly once, as the game writes it, without quotes.",
    )
    command.add_argument("--system", default="misc", help="Which package of facts/ to write into. Defaults to misc.")
    command.add_argument("--about", default="", help="What the fact is, in one line.")
    command.add_argument("--place", help="The fact's system as `overrides/layout/places.toml` lists it, e.g. `Sneaking`.")
    add_version(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    from idleonwikibot.facts.registry import all_facts

    archive = Archive(args.archive_root)
    try:
        found, resolved = resolve(archive, args.version)
        if found is None:
            return fail(f"no capture to read: {resolved.label}")
        source = archive.read_bundle(found.entry.sha256)
    except (MissingArtefact, KeyError) as error:
        return fail(error)
    if is_early(source):
        source = normalise(source)
    print(f"reading {resolved.label}'s bundle ({len(source):,} bytes)", flush=True)
    try:
        code = new_fact.code_around(parse(source).root_node, source, args.string)
        drafted = new_fact.draft(
            REPO_ROOT, args.name, args.system, args.string, code, args.about, resolved.label,
            args.place, frozenset(one.name for one in all_facts()),
        )
        written = new_fact.write(drafted)
    except new_fact.DraftRefused as error:
        return fail(error)
    print(f"the reader takes {len(code)} bytes of code:\n    {code[:300]}")
    for path in written:
        print(f"wrote {path.relative_to(REPO_ROOT)}")
    print()
    print("The record is the code itself, marked TODO: name the values and read each one.")
    print("Then: python -m pytest -q -n0 " + str(drafted.test_path.relative_to(REPO_ROOT)))
    return 0
