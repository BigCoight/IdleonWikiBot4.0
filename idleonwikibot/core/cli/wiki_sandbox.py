"""``wiki-sandbox`` -- list the logged-in account's sandbox, and delete named pages.

Prints every page under ``User:<account>/sandbox`` with its size, last edit,
Cargo rows and whether the client would refuse it, and deletes nothing unless
the run says ``--delete``. **Only the pages the run names are deleted**, and
each is checked again, live, by :meth:`Wiki.delete`, which refuses any title
outside the account's own sandbox whatever is named.

The account is the one the credentials log in as, so the survey logs in even on
a dry run. Logging in sends nothing to any page.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import sandbox
from idleonwikibot.core.wiki.client import Refused, Wiki, WikiError


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-sandbox",
        help="List the logged-in account's sandbox pages, and with --delete delete "
        "the ones named. Prints the plan and stops otherwise.",
    )
    command.add_argument(
        "--page",
        nargs="+",
        default=[],
        help="A page to delete: a full title, or the part after 'sandbox/'. "
        "Several may follow the flag.",
    )
    command.add_argument(
        "--pages-file",
        type=Path,
        help="A file naming pages to delete, one per line, as --page takes them.",
    )
    command.add_argument(
        "--reason",
        default=sandbox.REASON,
        help="The reason written to the deletion log for every page.",
    )
    add_api(command)
    command.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    command.add_argument(
        "--delete",
        action="store_true",
        help="Delete the named pages. Without this nothing is deleted.",
    )
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    from idleonwikibot.core.wiki import upload

    wiki = Wiki(api_for(args.api))
    try:
        username, password = upload.credentials(None, args.credentials)
        if not username or not password:
            return fail("the credentials name no wiki account or password")
        wiki.log_in(username, password)
        pages = sandbox.survey(wiki)
    except (upload.CredentialsProblem, WikiError) as error:
        return fail(error)

    prefix = wiki.sandbox()
    asked = list(args.page)
    if args.pages_file is not None:
        asked += args.pages_file.read_text(encoding="utf-8").splitlines()
    named = {_title(prefix, one) for one in asked if one.strip()}
    known = {page.title for page in pages}

    print(sandbox.render(pages, named))
    print()
    refused = [page for page in pages if page.refusals]
    stored = [page for page in pages if page.cargo]
    print(
        f"{len(pages)} pages under {prefix.rstrip('/')}; {len(refused)} refused; "
        f"{len(stored)} store Cargo rows"
    )
    if "delete" not in wiki.rights:
        print("this session holds no delete right: the bot password needs the grant "
              "'Delete pages, revisions, and log entries'")
    unknown = sorted(named - known)
    for title in unknown:
        print(f"  not in the sandbox, never deleted: {title}")
    going = [
        page.title for page in pages
        if page.title in named and not page.refusals and not page.root
    ]
    print(f"{len(going)} named page(s) would be deleted, reason: {args.reason!r}")

    if not args.delete:
        print()
        print("nothing was deleted. Pass --delete to delete the named pages.")
        return 0

    for title in going:
        try:
            wiki.delete(title, args.reason)
        except Refused as error:
            print(f"  refused {error}")
            continue
        except WikiError as error:
            return fail(error)
        print(f"  deleted {title}")
    return 0


def _title(prefix: str, given: str) -> str:
    """A named page as a full title: as given, or under the sandbox."""
    given = given.strip().replace("_", " ")
    return given if given.lower().startswith("user:") else prefix + given
