"""``wiki-module`` -- a subject module's first version, written from the subject's declaration.

``Module:<Subject>`` lays out the subject's tables on the wiki
(``Module:GameTable/doc``). The bot writes its first version once, from the
layouts the subject declares in Python, and **never rewrites it**: the wiki
maintains it after. ``--tables`` writes only the named tables' layouts, for a
table a game update adds to a subject whose module the wiki already keeps.

It writes a local file (``--out``, or the module's text on the screen), and
with ``--out`` the module's documentation page beside it (``<file>_doc.wiki``:
what the module is, linking the help and the reference), and sends nothing:
a module goes to the wiki as a sandbox draft with the maintainer's go, like
any page.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.cli.wiki_preview import find_subject
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki.module_layout import layouts, lua, module_doc, module_source
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    module = subcommands.add_parser(
        "wiki-module",
        help="Write a subject module's first version (Module:<Subject>) from the subject's declaration. "
        "Sends nothing.",
    )
    module.add_argument("subject", help="The subject's class name, e.g. Breeding.")
    module.add_argument("--version", help="Which build. Omit to use the newest capture.")
    module.add_argument("--tables", help="Only these tables' layouts, comma-separated, to add to a kept module.")
    module.add_argument("--out", type=Path, help="Write to this file. Without it the text is printed.")
    add_common(module)
    add_archive_root(module)
    module.set_defaults(handler=run_wiki_module)


def run_wiki_module(args: argparse.Namespace) -> int:
    try:
        subject = find_subject(args.subject)
        _directory, resolved = sections_for(Archive(args.archive_root), args.version, args.sections_root)
        built = subject(Source.for_version(Version(resolved.label, args.sections_root)), resolved.label)
        if args.tables:
            wanted = [one.strip() for one in args.tables.split(",") if one.strip()]
            found = layouts(built)
            unknown = [one for one in wanted if one not in found]
            if unknown:
                return fail(f"{subject.__name__} declares no table {', '.join(unknown)}")
            text = "\n\n".join(f"layout.{name} = {lua(found[name])}" for name in wanted) + "\n"
        else:
            text = module_source(built)
    except (LookupError, MissingArtefact, NotExtracted, FileNotFoundError, KeyError) as error:
        return fail(error)
    if not args.out:
        print(text)
        return 0
    args.out.write_text(text, encoding="utf-8")
    print(f"wrote {args.out}")
    if not args.tables:
        doc = args.out.with_name(f"{args.out.stem}_doc.wiki")
        doc.write_text(module_doc(built), encoding="utf-8")
        print(f"wrote {doc}")
    return 0


__all__ = ["add_parser", "run_wiki_module"]
