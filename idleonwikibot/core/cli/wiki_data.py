"""``wiki-data`` -- build the pages this project owns and write them to disk.

Every other wiki command renders a page the wiki already has. This one builds
the pages **the bot owns outright**: created by it, replaced by it, and
carrying a notice saying so. **It sends nothing**: `wiki-update` compares them
with the wiki and sends the ones that differ.

``--only`` narrows a run to one subject. A run that rewrites every data page
is the ordinary one, but a build extracted at an older format than the code
reads is a reason to put up the page that has been checked and leave the rest
alone rather than rewrite eight pages nobody has looked at.

**Only the data pages are ever sent**, by `wiki-update`. The module, the store
template, the display templates and the notes page are written once by a person
and then belong to whoever maintains the wiki; `data_pages.only_data` refuses
anything that is not a ``Module:*/data.json``.

The pages are written to ``exported/<version>/wiki/`` with a manifest giving
each one its title.

**A page title is not a filename**, which is why the manifest exists:
``Module:IdleonWikiBot/Companions.json`` cannot be a file on Windows.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.wiki import data_pages, glyphs
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import DataPage
from idleonwikibot.repos.version import Version

#: Where the owned pages are written, beside the rendered ones.
FOLDER = "wiki"

#: The manifest naming each file's page, since a title cannot be a filename.
MANIFEST = "_pages.json"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    write = subcommands.add_parser(
        "wiki-data",
        help="Build the data pages this project owns and write them under "
        "exported/. Sends nothing; wiki-update puts them on the wiki.",
    )
    add_build_arguments(write)
    add_common(write)
    add_archive_root(write)
    write.set_defaults(handler=run_wiki_data)


def add_build_arguments(parser: argparse.ArgumentParser) -> None:
    """The arguments that choose which build and which pages."""
    parser.add_argument("--version", help="Which build. Omit to use the newest capture.")
    parser.add_argument(
        "--only",
        help="Just the pages whose title mentions this, case-insensitively.",
    )


def build_pages(args: argparse.Namespace) -> tuple[str, list[DataPage]]:
    """The build's label and every page it produces, narrowed by ``--only``.

    Raises:
        MissingArtefact, NotExtracted, FileNotFoundError, KeyError: The build
            cannot be read.
        LookupError: ``--only`` matches no page.
    """
    _directory, resolved = sections_for(
        Archive(args.archive_root), args.version, args.sections_root
    )
    source = Source.for_version(Version(resolved.label, args.sections_root))
    owned = data_pages.pages(source, resolved.label, args.only)
    if args.only:
        wanted = args.only.lower()
        owned = [one for one in owned if wanted in one.title.lower()]
        if not owned:
            raise LookupError(f"no data page's title mentions {args.only!r}")
    return resolved.label, owned


def write_local(args: argparse.Namespace, label: str, owned: list[DataPage]) -> Path:
    """Write the pages and their manifest under ``exported/<label>/wiki/``."""
    sections: Path = args.sections_root
    root = sections.parent / "exported" / label / FOLDER
    root.mkdir(parents=True, exist_ok=True)
    for page in owned:
        (root / page.filename).write_text(page.text, encoding="utf-8", newline="\n")
    (root / MANIFEST).write_text(
        json.dumps([one.as_manifest() for one in owned], indent=2) + "\n",
        encoding="utf-8",
    )
    return root


def run_wiki_data(args: argparse.Namespace) -> int:
    try:
        label, owned = build_pages(args)
    except (MissingArtefact, NotExtracted, FileNotFoundError, KeyError, LookupError) as error:
        return fail(error)
    root = write_local(args, label, owned)
    for page in owned:
        print(f"  {len(page.text):8,} bytes  {page.title}")
    print(f"{len(owned)} pages -> {root}")
    for line in glyphs.unmapped((page.title, page.text) for page in owned):
        print(f"  glyph not drawn  {line}")
    print()
    print("nothing was sent. `wiki-update` puts these on the wiki.")
    return 0
