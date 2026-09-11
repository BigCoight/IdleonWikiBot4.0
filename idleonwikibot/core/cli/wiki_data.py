"""``wiki-data`` -- write the pages this project owns, and put them on the wiki.

Every other wiki command renders a page the wiki already has. This one writes
the handful **the bot owns outright**: created by it, replaced by it, and
carrying a notice saying so. Today that is the companion data module, which the
wiki has no equivalent of at all.

``--only`` narrows a run to one subject. A run that rewrites every data page
is the ordinary one, but a build extracted at an older format than the code
reads is a reason to put up the page that has been checked and leave the rest
alone rather than rewrite eight pages nobody has looked at.

**Only the data pages are ever sent.** The module, the store template, the
display templates and the notes page are written once by a person and then
belong to whoever maintains the wiki; `data_pages.only_data` refuses anything
that is not a ``Module:*/data.json``, so a page added to the owned list by
mistake stops the run rather than overwriting an editor's work.

**The upload is never the default**, as `wiki-upload`'s is not. The pages are
written to ``exported/<version>/wiki/`` with a manifest giving each one its
title, and nothing is sent unless the run says ``--upload``.

**A page title is not a filename**, which is why the manifest exists:
``Module:IdleonWikiBot/Companions.json`` cannot be a file on Windows.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version

#: Where the owned pages are written, beside the rendered ones.
FOLDER = "wiki"

#: The manifest naming each file's page, since a title cannot be a filename.
MANIFEST = "_pages.json"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    write = subcommands.add_parser(
        "wiki-data",
        help="Write the data pages this project owns on the wiki, and with "
        "--upload put them there. Prints what it would do and stops otherwise.",
    )
    write.add_argument("--version", help="Which build. Omit to use the newest capture.")
    write.add_argument(
        "--only",
        help="Just the pages whose title mentions this, case-insensitively. "
        "For putting one subject up without rewriting the rest.",
    )
    add_api(write)
    write.add_argument(
        "--username",
        help="The wiki account. The password is read from the environment and "
        "is never printed or stored.",
    )
    write.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    write.add_argument(
        "--upload",
        action="store_true",
        help="Actually put the pages on the wiki. Without this nothing is sent.",
    )
    add_common(write)
    add_archive_root(write)
    write.set_defaults(handler=run_wiki_data)


def run_wiki_data(args: argparse.Namespace) -> int:
    try:
        _directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        source = Source.for_version(Version(resolved.label, args.sections_root))
        owned = data_pages.pages(source, resolved.label)
    except (MissingArtefact, NotExtracted, FileNotFoundError, KeyError) as error:
        return fail(error)

    if args.only:
        wanted = args.only.lower()
        owned = [one for one in owned if wanted in one.title.lower()]
        if not owned:
            return fail(f"no data page's title mentions {args.only!r}")

    root = args.sections_root.parent / "exported" / resolved.label / FOLDER
    root.mkdir(parents=True, exist_ok=True)
    for page in owned:
        (root / page.filename).write_text(page.text, encoding="utf-8", newline="\n")
        print(f"  {len(page.text):8,} bytes  {page.title}")
    (root / MANIFEST).write_text(
        json.dumps([one.as_manifest() for one in owned], indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"{len(owned)} pages -> {root}")

    if not args.upload:
        print()
        print("nothing was sent. Pass --upload to put these on the wiki.")
        return 0

    from idleonwikibot.core.wiki import upload

    try:
        username, password = upload.credentials(args.username, args.credentials)
    except upload.CredentialsProblem as error:
        return fail(error)
    if not username:
        return fail(f"no wiki account: pass --username or set ${upload.USER_VAR}")
    if not password:
        return fail(f"no wiki password: set ${upload.PASSWORD_VAR}")

    try:
        sending = data_pages.only_data(owned)
    except data_pages.NotOurs as error:
        return fail(error)

    wiki = Wiki(api_for(args.api))
    try:
        wiki.log_in(username, password)
        for page in sending:
            wiki.edit(
                page.title,
                page.text,
                f"Generated from {resolved.label}",
                content_model=page.content_model,
            )
            print(f"  wrote {page.title}")
            for stored in _refresh(wiki, page.title, resolved.label):
                print(f"    re-stored {stored}")
    except WikiError as error:
        return fail(error)
    return 0


def _refresh(wiki: Wiki, data_page: str, label: str) -> list[str]:
    """Re-store the Cargo rows a data page feeds, and say which pages were told.

    **Writing the data page changes no table.** Cargo writes a row when the page
    that stores it is parsed, and a data page is read by a module rather than
    parsed itself -- so without this the wiki keeps serving the previous build's
    rows while the JSON beside them says otherwise, and nothing looks wrong.

    `action=purge` with `forcelinkupdate` is the documented way and **does not
    work on this wiki** -- measured, three pages purged and not one row moved.
    A save with the page's own text does, which is what `null_edit` is.

    The storing pages are asked for rather than listed here: items take four and
    a subject that outgrows its page gains another, and a list in the code would
    be a second place to remember that.
    """
    module = data_page.removesuffix(data_pages.DATA_SUFFIX)
    told: list[str] = []
    for title in wiki.stored_by(module):
        if wiki.null_edit(title, f"Re-storing rows from {label}"):
            told.append(title)
    return told
