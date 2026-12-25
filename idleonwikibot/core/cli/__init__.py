"""Command line entry point.

**Everything is an argument.** A pipeline driven by editing source before each
run keeps the version numbers in the commit history rather than in the command
somebody typed.

The bundle is read straight out of the Steam install by default, so there is no
copy-it-out-of-the-asar step: nothing has to be extracted by hand, dropped in the
project root, or run through prettier first.

On patch day there is one command, ``update``: it reads the installed build, runs
the whole pipeline over it, files the result in the archive, and prints what
changed since the last capture. Everything else is that flow taken apart.

One module per command, and registration is an explicit list rather than another
walk of the package. The repositories are discovered because there are 150 of
them and they are data; the commands are code, and the order they appear in
``--help`` is a decision rather than an alphabetisation.

Examples::

    python -m idleonwikibot update                        # patch day, start to finish
    python -m idleonwikibot game                          # what is installed, and is it captured
    python -m idleonwikibot archive list                  # what has been captured
    python -m idleonwikibot changelog                     # re-read the last two captures
    python -m idleonwikibot images                        # the newest capture's art, readable
    python -m idleonwikibot commands                      # every command, what it needs
    python -m idleonwikibot release                       # assign the next version number

    python -m idleonwikibot extract --version 1.19        # the archived 1.19 bundle
    python -m idleonwikibot extract --bundle N.js         # or an explicit file
    python -m idleonwikibot export                        # newest capture -> exported/
    python -m idleonwikibot wiki                          # its pages, as wikitext
    python -m idleonwikibot sections --version 1.19 --failed
    python -m idleonwikibot new-repo JadeUpgrade --section JadeUpg

    python -m idleonwikibot sections-diff 1.18 1.19        # what the bundle gained
    python -m idleonwikibot data-diff 1.18 1.19            # which rows and fields moved
    python -m idleonwikibot logic-diff 1.18 1.19           # which rules changed
    python -m idleonwikibot assets-diff 1.18 1.19          # what art changed

    python -m idleonwikibot logic --version 1.19                          # what logic exists
    python -m idleonwikibot logic --version 1.19 ArbitraryCode             # its branches
    python -m idleonwikibot logic --version 1.19 ArbitraryCode CrystalSpawn
    python -m idleonwikibot logic --version 1.19 --markdown   # -> exported/1.19/logic/
    python -m idleonwikibot app                               # all of it, in a browser

**One word per concept.** ``--version`` is always which build,
and it is always resolved through the archive; a **pair** of builds is always two
positionals; an explicit input file is always ``--bundle`` or ``--pak`` and never
positional. On the read side ``--version`` is optional and means the newest
capture, and the command says which it chose.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli import (
    app,
    archive,
    bonus_evidence,
    bonus_sweep,
    changelog,
    check,
    commands,
    diff,
    export,
    extract,
    facts_history,
    game,
    health,
    hooks,
    images,
    library,
    logic,
    move_places,
    naming,
    new_fact,
    new_repo,
    new_subject,
    not_yet_read,
    output_compare,
    promote_overlay,
    recover,
    release,
    review_measure,
    sections,
    server,
    sprites,
    sweep,
    try_rule,
    unread_bonuses,
    update,
    update_checklist,
    update_report,
    wiki,
    wiki_animations,
    wiki_build_names,
    wiki_changes,
    wiki_check,
    wiki_data,
    wiki_diff,
    wiki_edit_once,
    wiki_files,
    wiki_glyphs,
    wiki_help_index,
    wiki_history_calls,
    wiki_item_migrate,
    wiki_lab_board,
    wiki_module,
    wiki_pages,
    wiki_pictures,
    wiki_preview,
    wiki_prose,
    wiki_publish,
    wiki_purge,
    wiki_sailing_map,
    wiki_sandbox,
    wiki_star_maps,
    wiki_update,
    wiki_upload,
    wiki_world_maps,
)
from idleonwikibot.paths import EXPORTED_ROOT, SECTIONS_ROOT

#: Every command module, in the order its commands should appear in ``--help``:
#: the pipeline first, then the comparisons, then patch day. A module registers
#: one command or a family of them, and sets its own handler, so nothing here
#: has to know how many commands each one carries.
COMMAND_MODULES = (
    extract,
    export,
    wiki,
    wiki_changes,
    wiki_diff,
    wiki_upload,
    wiki_prose,
    wiki_data,
    wiki_update,
    wiki_publish,
    wiki_preview,
    wiki_module,
    wiki_pages,
    wiki_edit_once,
    wiki_item_migrate,
    wiki_build_names,
    wiki_history_calls,
    wiki_files,
    wiki_pictures,
    wiki_animations,
    unread_bonuses,
    wiki_sailing_map,
    wiki_world_maps,
    wiki_glyphs,
    wiki_star_maps,
    wiki_lab_board,
    wiki_sandbox,
    wiki_purge,
    wiki_check,
    wiki_help_index,
    update_checklist,
    logic,
    sections,
    new_repo,
    new_fact,
    new_subject,
    diff,
    output_compare,
    check,
    library,
    health,
    hooks,
    review_measure,
    move_places,
    game,
    server,
    commands,
    naming,
    app,
    update,
    promote_overlay,
    update_report,
    not_yet_read,
    facts_history,
    archive,
    bonus_evidence,
    bonus_sweep,
    try_rule,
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
