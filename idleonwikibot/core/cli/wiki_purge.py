"""``wiki-purge`` -- purge or null-edit every page that transcludes a template.

Counts the pages first and sends nothing without ``--upload``. ``--missing-rows``
keeps only the pages that hold no row in a Cargo table: the refill after a table
is recreated.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core import credentials_file
from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import maintenance
from idleonwikibot.core.wiki.client import Wiki, WikiError


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-purge",
        help="Purge, or with --null-edit null-edit, every page that transcludes a "
        "template. Prints the count and stops unless --upload is given.",
    )
    command.add_argument("--embedding", required=True, metavar="TEMPLATE",
                         help="The template, with its namespace: \"Template:ItemInfobox\".")
    command.add_argument("--namespace", help="Only pages in this namespace number (0 is articles). Default all.")
    command.add_argument(
        "--null-edit",
        action="store_true",
        help="Save each page's own text instead of purging it: no revision, and the "
        "page is parsed again, which stores Cargo rows and a page's search image. "
        "A purge stores neither.",
    )
    command.add_argument(
        "--missing-rows",
        metavar="TABLE",
        help="Keep only the pages that hold no row in this Cargo table (needs --null-edit).",
    )
    add_api(command)
    command.add_argument("--credentials", type=Path, help="A credentials file other than the default.")
    command.add_argument("--upload", action="store_true", help="Do it. Without this only the count is printed.")
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    from idleonwikibot.core.wiki import upload

    if args.missing_rows and not args.null_edit:
        return fail("--missing-rows needs --null-edit: a purge stores no rows")
    wiki = Wiki(api_for(args.api))
    try:
        if args.missing_rows:
            pages, calling = maintenance.unstored(wiki, args.embedding, args.missing_rows, args.namespace)
            print(f"{calling} page(s) transclude {args.embedding}, {len(pages)} hold no {args.missing_rows} row")
        else:
            pages = wiki.embedded_in(args.embedding, namespace=args.namespace)
            print(f"{len(pages)} page(s) transclude {args.embedding}")
        if not args.upload:
            print("nothing done. Pass --upload to " + ("null-edit" if args.null_edit else "purge") + " them.")
            return 0
        username, password = upload.credentials(None, args.credentials)
        if not username or not password:
            return fail("the credentials name no wiki account or password")
        wiki.log_in(username, password)
        if args.null_edit:
            done, failed = maintenance.null_edit(wiki, pages)
            print(f"done: {done} null-edited, {len(failed)} failed")
            for title, error in failed[:20]:
                print(f"  {title}: {error}")
            return 1 if failed else 0
        done, count = maintenance.purge(wiki, pages)
        print(f"done: {done} purged, {count} failed")
        return 1 if count else 0
    except (credentials_file.CredentialsProblem, WikiError) as error:
        return fail(error)
