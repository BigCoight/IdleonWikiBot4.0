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

**``--draft <file> --render <dir>`` writes nothing to the wiki and needs no
login.** It builds the draft's subject (``core/wiki/subject_draft.py``) and
renders the sandbox page's text with ``action=parse``, the draft's data page
swapped in by TemplateSandbox, through the live ``Module:GameTable`` and its
styles. It saves the render, the site's stylesheets read through ``api.php``
(``MediaWiki:Timeless.css`` holds the theme's colours) and a report of the
problems the render shows and the pictures the wiki lacks, as
``<dir>/<Subject>.html``, ``.css`` and ``.json``; the app's subject builder
draws those at phone and desktop width. Any problem exits 1, after saving.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from idleonwikibot.core.cli import progress
from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.cli.wiki_update import log_in, send_pages
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import data_pages, update_checks, update_plan
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.subject_draft import SubjectDraft, subject_class
from idleonwikibot.core.wiki.update_plan import SENDS, State
from idleonwikibot.repos._core.version import Version

#: Where a page title is read on the wiki.
ARTICLE = "https://idleon.wiki/wiki/"
#: The site's own stylesheets, read through api.php: the theme's colours are in
#: the first. The skin's core stylesheet is served only by load.php and is not read.
STYLES = ("MediaWiki:Timeless.css", "MediaWiki:Mobile.css")
#: The title a draft is rendered as: outside the main namespace, so it gets no categories.
PREVIEW_TITLE = "Help:Bot Data/Preview/{name}"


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
    preview.add_argument(
        "--draft", type=Path,
        help="Render a saved draft instead, writing nothing to the wiki; needs --render.",
    )
    preview.add_argument("--render", type=Path, help="With --draft: the folder the render and its report go to.")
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


def render_problems(html: str) -> list[str]:
    """What a render shows that it must not: errors, bad numbers, leaked braces, preformatted text."""
    found = update_checks.problems(html)
    # GameTable's TemplateStyles print their own closing braces inside <style>.
    text = re.sub(r"<style[^>]*>.*?</style>", "", html, flags=re.S)
    found += [name for sign, name in (("{{", "leaked {{"), ("}}", "leaked }}"), ("<pre", "<pre>")) if sign in text]
    return found


def run_draft_render(args: argparse.Namespace) -> int:
    """Render a saved draft as the wiki would draw it, saving the render and its report."""
    if args.render is None:
        return fail("--draft needs --render, the folder the render goes to")
    progress.stages("building the data page", "checking pictures", "rendering", "reading styles")
    try:
        draft = SubjectDraft.read(args.draft)
        if draft.name.lower() != args.subject.lower():
            raise ValueError(f"the draft is for {draft.name}, not {args.subject}")
        made = subject_class(draft)
        _directory, resolved = sections_for(Archive(args.archive_root), args.version or draft.build or None,
                                            args.sections_root)
        progress.stage("building the data page")
        built = made(Source.for_version(Version(resolved.label, args.sections_root)), resolved.label)
        page = built.page()
        wiki = Wiki(api_for(args.api))
        progress.stage("checking pictures")
        missing = wiki.missing_files(built.pictures())
        optional = wiki.missing_files(built.pictures(optional=True))
        progress.stage("rendering")
        html = wiki.rendered_with(PREVIEW_TITLE.format(name=draft.name), sandbox_text(made, "GameTable"),
                                  page.title, page.text, "json")
        progress.stage("reading styles")
        css = "\n".join(f"/* {title} */\n{wiki.read(title) or ''}" for title in STYLES)
    except (ValueError, KeyError, LookupError, MissingArtefact, NotExtracted, FileNotFoundError,
            WikiError) as error:
        return fail(error)
    problems = render_problems(html)
    report = {"subject": draft.name, "build": resolved.label, "bytes": len(page.text.encode("utf-8")),
              "rows": {name: len(table.get("rows", []))
                       for name, table in json.loads(page.text)["_tables"].items()},
              "problems": problems, "missing": missing, "optional_missing": optional}
    args.render.mkdir(parents=True, exist_ok=True)
    (args.render / f"{draft.name}.html").write_text(html, encoding="utf-8")
    (args.render / f"{draft.name}.css").write_text(css, encoding="utf-8")
    (args.render / f"{draft.name}.json").write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    print(f"build {resolved.label}; {draft.name}: {page.title}, {report['bytes']:,} bytes, rows {report['rows']}")
    for name in missing:
        print(f"  not on the wiki: File:{name}")
    for name in optional:
        print(f"  not on the wiki, drawn only once uploaded: File:{name}")
    for name in problems:
        print(f"  the render shows: {name}")
    print(f"rendered to {args.render / (draft.name + '.html')}; nothing was written to the wiki.")
    return 1 if problems or missing else 0


def run_wiki_preview(args: argparse.Namespace) -> int:
    if args.draft is not None:
        return run_draft_render(args)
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


__all__ = ["add_parser", "find_subject", "render_problems", "run_draft_render", "run_wiki_preview",
           "sandbox_text"]
