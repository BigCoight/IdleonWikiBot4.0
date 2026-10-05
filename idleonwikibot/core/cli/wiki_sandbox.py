"""``wiki-sandbox`` -- list the bot's sandboxes, and delete named ones.

Prints every sandbox the bot may delete (the account's ``User:`` sandbox, and
the ``Module:`` and ``Template:`` pages named ``*/sandbox`` or ``*/test``) with
its size, last edit, Cargo rows, ledger entry and whether the client would
refuse it, and deletes nothing unless the run says ``--delete``. **Only the
pages the run names are deleted**, and each is checked again, live, by
:meth:`Wiki.delete`, which refuses any page that is not a bot-only, unused
sandbox whatever is named.

``--backfill`` enters the pages the bot made before the ledger existed
(``wiki/_bot_pages.json``) and prints how each was matched. It writes that
local file and nothing on the wiki.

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
        help="List the bot's sandbox pages, and with --delete delete the ones "
        "named. Prints the plan and stops otherwise.",
    )
    command.add_argument(
        "--page",
        nargs="+",
        default=[],
        help="A page to delete: a full title (User:, Module: or Template:), or the "
        "part after 'User:<account>/sandbox/'. "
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
        "--backfill",
        action="store_true",
        help="Enter the bot's earlier pages in the local ledger and print how each "
        "was matched. Writes no wiki page.",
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
        ledger = wiki.ledger_of_pages()
        pages = sandbox.survey(wiki, ledger)
    except (upload.CredentialsProblem, WikiError) as error:
        return fail(error)

    prefix = wiki.sandbox()
    asked = list(args.page)
    if args.pages_file is not None:
        asked += args.pages_file.read_text(encoding="utf-8").splitlines()
    named = {_title(prefix, one) for one in asked if one.strip()}
    known = {page.title for page in pages}

    if args.backfill:
        root = Path(__file__).resolve().parents[3]
        titles = [page.title for page in pages if not page.root]
        evidence = sandbox.repo_evidence(titles, root)
        added = sandbox.backfill(pages, ledger, wiki.account, evidence)
        for entry in added:
            ledger.entries[entry.title] = entry
            print(f"  ledger + {entry.title} ({entry.how})")
        ledger.save()
        print(f"{len(added)} page(s) entered in {ledger.path}")
        return 0

    print(sandbox.render(pages, named))
    print()
    refused = [page for page in pages if page.refusals]
    stored = [page for page in pages if page.cargo]
    print(
        f"{len(pages)} sandbox pages (user sandbox {prefix.rstrip('/')}); {len(refused)} refused; "
        f"{len(stored)} store Cargo rows"
    )
    if "delete" not in wiki.rights:
        print("this session holds no delete right: the bot password needs the grant "
              "'Delete pages, revisions, and log entries'")
    unknown = sorted(named - known)
    for title in unknown:
        print(f"  not a sandbox page, never deleted: {title}")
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
    named = given.lower().startswith(("user:", "module:", "template:"))
    return given if named else prefix + given
