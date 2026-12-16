"""``library`` -- write the docs/ catalogues of shared helpers by need, and the sections page, and each place's repository index."""

from __future__ import annotations

import argparse

from idleonwikibot.core.tools import declarations_page, library, sections_page
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.place_index import write_indexes
from idleonwikibot.views.place_index import view_index_texts


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "library",
        help="Write docs/library.md and docs/fact_library.md: every shared function and class by the need it "
        "answers; docs/sections.md: every section of the newest build, its shape and the declaration that fits; docs/declarations.md: which declaration to use, by job; and repos/<area>/<system>/index.py and views/<area>/<system>/index.py, every repository and view at each place.",
    )
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    for path, lines in library.write().items():
        print(f"{path}: {lines} lines")
    page = sections_page.write()
    if page is None:
        print(f"{sections_page.SECTIONS_FILE}: not written, no build is extracted under {SECTIONS_ROOT}")
    else:
        print(f"{sections_page.SECTIONS_FILE}: {page} lines")
    print(f"{declarations_page.PAGE}: {declarations_page.write()} lines")
    for written in [*write_indexes(), *write_indexes(view_index_texts())]:
        print(f"{written}: rewritten")
    return 0
