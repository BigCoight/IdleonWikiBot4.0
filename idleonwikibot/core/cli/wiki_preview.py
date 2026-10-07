"""``wiki-preview`` -- a declared subject's tables on a sandbox page, and its link.

One subject, by its class name. The run builds the subject's data page, checks
every picture it names is on the wiki, and plans two writes: the data page
(``Module:<Subject>/data.json``), compared with the live one as ``wiki-update``
compares it, and a page under the logged-in account's sandbox holding one
``{{#invoke:GameTable|table|<Subject>|<table>}}`` per declared table. It prints
the plan and sends nothing; ``--upload`` sends both and prints the sandbox
page's link.

**The data page is published first, and changes no live render.** It keeps
every key the subject's unconverted module reads, beside ``_tables``, so the
articles drawing from it draw as before; the sandbox page then calls the real
data.

**A missing picture stops the run before anything is written**, each file
named, so it can be uploaded first: a table drawn with a red link is not a
preview of anything. **So does a note filling a column the data leaves
empty** (``notes.audit``): a table stands with its notes page emptied of game
facts.

**The sandbox page holds the calls, never their output**: what is reviewed is
what an article would hold. ``--module GameTable/sandbox`` draws through a
draft of the generic module instead.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.cli.wiki_update import log_in, send_pages
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.wiki import data_pages, update_plan
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.update_plan import SENDS, State
from idleonwikibot.repos.version import Version

#: Where a page title is read on the wiki.
ARTICLE = "https://idleon.wiki/wiki/"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    preview = subcommands.add_parser(
        "wiki-preview",
        help="Publish one declared subject's data page and a sandbox page drawing "
        "its tables, then print the link. Prints the plan otherwise.",
    )
    preview.add_argument("subject", help="The subject's class name, e.g. Divinity.")
    preview.add_argument("--version", help="Which build. Omit to use the newest capture.")
    preview.add_argument(
        "--module",
        default="GameTable",
        help="The module the sandbox page invokes: GameTable, or GameTable/sandbox for a draft.",
    )
    add_api(preview)
    preview.add_argument("--username", help="The wiki account.")
    preview.add_argument("--credentials", type=Path, help="A credentials file other than the default.")
    preview.add_argument("--upload", action="store_true", help="Actually send. Without this nothing is sent.")
    add_common(preview)
    add_archive_root(preview)
    preview.set_defaults(handler=run_wiki_preview)


def find_subject(name: str) -> type[Subject]:
    """The declared subject of this class or wiki name, either case.

    Raises:
        LookupError: Naming the declared subjects, where none is called that.
    """
    found = [one for one in data_pages.declared() if name.lower() in (one.__name__.lower(), one.wiki_name().lower())]
    if not found:
        known = ", ".join(sorted(one.__name__ for one in data_pages.declared()))
        raise LookupError(f"no declared subject is called {name!r}; the declared ones are {known}")
    return found[0]


def sandbox_text(subject: type[Subject], module: str) -> str:
    """The sandbox page: one heading and one bare call per declared table.

    A table laid out by the subject's own module (data only) is called on that
    module, as an article calls it; one the data page lays out, on ``module``.
    """
    wiki = subject.wiki_name()
    lines = [f"Every table [[Module:{wiki}/data.json]] declares, drawn by [[Module:{module}]] or by "
             f"[[Module:{wiki}]].", ""]
    for name, table in subject.tables().items():
        call = (f"{{{{#invoke:{wiki}|{name}}}}}" if isinstance(table, Table) and not table.columns
                else f"{{{{#invoke:{module}|table|{wiki}|{name}}}}}")
        lines += [f"== {table.caption or name} ==", call, ""]
    return "\n".join(lines)


def run_wiki_preview(args: argparse.Namespace) -> int:
    try:
        subject = find_subject(args.subject)
        _directory, resolved = sections_for(Archive(args.archive_root), args.version, args.sections_root)
        built = subject(Source.for_version(Version(resolved.label, args.sections_root)), resolved.label)
        page = built.page()
    except (LookupError, MissingArtefact, NotExtracted, FileNotFoundError, KeyError) as error:
        return fail(error)

    wiki = Wiki(api_for(args.api))
    try:
        missing = wiki.missing_files(built.pictures())
        if missing:
            print(f"STOPPED: {len(missing)} picture(s) the tables name are not on the wiki; upload them first:")
            for name in missing:
                print(f"  File:{name}")
            return 1
        for name in wiki.missing_files(built.pictures(optional=True)):
            print(f"  not on the wiki, drawn only once uploaded: File:{name}")
        broken = built.notes_problems(wiki.read)
        if broken:
            print(f"STOPPED: {len(broken)} note(s) break the notes rule; move each value into the data:")
            for line in broken:
                print(f"  {line}")
            return 1
        problem = log_in(wiki, args, required=args.upload)
        if problem:
            return fail(problem)
        account = wiki.account or "<account>"
        sandbox = f"User:{account}/sandbox/{subject.wiki_name()}"
        live = wiki.revisions([page.title, sandbox])
        entry = update_plan.classify(page, live.get(page.title), resolved.label, wiki.account, (), (), ())
    except WikiError as error:
        return fail(error)

    text = sandbox_text(subject, args.module)
    there = live.get(sandbox)
    print(f"build {resolved.label}; {subject.__name__}; pictures checked: {len(built.pictures())} on the wiki")
    print(f"  {page.title}: {entry.state.value} -- {entry.note}")
    print(f"  {sandbox}: {'unchanged' if there and there.text.strip() == text.strip() else 'written'}")
    if entry.state is State.EDITED:
        print(f"STOPPED: {page.title} was last saved by someone other than {wiki.account}; nothing was sent.")
        return 1
    if there and there.user != wiki.account and wiki.account:
        print(f"STOPPED: {sandbox} was last saved by {there.user}; nothing was sent.")
        return 1
    if not args.upload:
        print()
        print(text)
        print("nothing was sent. Pass --upload to send the data page and write the sandbox page.")
        return 0
    try:
        if entry.state in SENDS and send_pages(wiki, [entry], resolved.label, scan_all=False):
            return 1
        now = wiki.revisions([sandbox]).get(sandbox)
        if (now.revid if now else None) != (there.revid if there else None):
            return fail(f"{sandbox} moved while the run was working; stopped")
        if not (there and there.text.strip() == text.strip()):
            wiki.edit(sandbox, text, f"Preview of {subject.wiki_name()}'s declared tables")
    except WikiError as error:
        return fail(error)
    print(f"preview: {ARTICLE}{sandbox.replace(' ', '_')}")
    return 0


__all__ = ["add_parser", "find_subject", "run_wiki_preview", "sandbox_text"]
