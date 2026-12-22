"""``wiki-pages`` -- set a subject's presentation pages up, once.

The module, the store template and the display templates that make the wiki read
a subject's Cargo data are written once and then belong to whoever maintains the
wiki. They live in ``wiki/``; this puts them there so the once does not have to
be a person pasting fifty-five files.

**Created, never edited.** A page that is already on the wiki is left alone and
reported as such. That is not a limitation of this command, it is the whole of
what it promises: after the first write the page is somebody's, and a run that
replaced it would undo their work with nothing saying it had.

``--overwrite`` is how a page still being designed is iterated on. It is off by
default, asked for by name, and the diff of what it would replace is printed
before anything is sent -- so overwriting an editor's improvement is possible
but cannot be silent.

**Nothing here writes the marker**, and that is deliberate. The marker promises
that the next run replaces the page, which is true of a data module and false of
a template somebody now maintains.
"""

from __future__ import annotations

import argparse
import difflib
from pathlib import Path

from idleonwikibot.core import credentials_file
from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import handover, upload
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.read_client import BATCH

#: What the edit summary says. Named so a wiki's history shows where a page came
#: from without anybody having to ask.
SUMMARY = "Set up from the bot's wiki/ folder; this page is yours to maintain"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    pages = subcommands.add_parser(
        "wiki-pages",
        help="Create the presentation pages a subject needs, once. Prints what "
        "it would do and stops unless --upload is given.",
    )
    pages.add_argument(
        "--subject",
        help="Only pages whose title mentions this, case-insensitively. Omit "
        "for every page in wiki/.",
    )
    add_api(pages)
    pages.add_argument(
        "--username",
        help="The wiki account. The password is never printed or stored.",
    )
    pages.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    pages.add_argument(
        "--upload",
        action="store_true",
        help="Actually create the pages. Without this nothing is sent.",
    )
    pages.add_argument(
        "--overwrite",
        action="store_true",
        help="Also rewrite pages that are already there, for iterating on one "
        "still being designed. Off by default: after the first write the page "
        "belongs to whoever maintains the wiki.",
    )
    pages.add_argument(
        "--diff", action="store_true", help="Show what would change on each page."
    )
    pages.add_argument(
        "--yes", action="store_true", help="Do not ask. For a run with nobody watching."
    )
    pages.set_defaults(handler=run_wiki_pages)


def run_wiki_pages(args: argparse.Namespace) -> int:
    try:
        wanted = (
            handover.for_subject(args.subject)
            if args.subject
            else handover.read()
        )
    except (handover.NotHandedOver, OSError) as error:
        return fail(error)
    if not wanted:
        return fail(
            f"no page in {handover.FOLDER.name}/ mentions {args.subject!r}"
        )

    wiki = Wiki(api_for(args.api))
    titles = [one.title for one in wanted]
    current: dict[str, str | None] = {}
    try:
        # `read_many` refuses more than the wiki's own per-request limit rather
        # than truncating, and the folder is already over it.
        for at in range(0, len(titles), BATCH):
            current.update(wiki.read_many(titles[at : at + BATCH]))
    except WikiError as error:
        return fail(error)

    run = upload.Run()
    for page in wanted:
        run.plans.append(
            upload.plan_page(
                page.title,
                page.text,
                current.get(page.title),
                version="",
                ownership=upload.Ownership.HANDED_OVER,
                overwrite=args.overwrite,
            )
        )
    _print_plan(run, args.diff)

    writing = [
        one
        for one in run.plans
        if one.action in (upload.Action.CREATE, upload.Action.EDIT)
    ]
    if not args.upload:
        print()
        print("dry run -- nothing was sent. Pass --upload to create these pages.")
        return 0
    if not writing:
        print()
        print("nothing to do -- every page is already there.")
        return 0

    if not args.yes and not _confirmed(writing):
        print("cancelled -- nothing was sent.")
        return 1

    try:
        username, password = upload.credentials(args.username, args.credentials)
    except credentials_file.CredentialsProblem as error:
        return fail(error)
    if not username or not password:
        return fail(
            f"no wiki account: pass --username, set ${upload.USER_VAR} and "
            f"${upload.PASSWORD_VAR}, or put both in "
            f"{args.credentials or credentials_file.credentials_home()}"
        )

    models = {one.title: one.content_model for one in wanted}
    sent: list[str] = []
    try:
        wiki.log_in(username, password)
        for plan in writing:
            wiki.edit(
                plan.title, plan.text, SUMMARY, content_model=models[plan.title]
            )
            sent.append(plan.title)
            print(f"  {plan.action} {plan.title}")
    except WikiError as error:
        # **What was written, and what was not.** The plan is printed before
        # anything is sent, so a run that stops on its first page shows the
        # same list as one that wrote every page -- which is how five templates
        # were read as published when the module before them had been refused.
        left = [one.title for one in writing if one.title not in sent]
        print()
        print(f"stopped after {len(sent)} of {len(writing)}.")
        if left:
            print("not attempted: " + ", ".join(left))
            print("Fix what the wiki refused and run this again; what did go is skipped.")
        return fail(error)
    return 0


def _confirmed(writing: list[upload.Plan]) -> bool:
    """Say what is about to happen, and take anything but yes for no."""
    creating = sum(1 for one in writing if one.action is upload.Action.CREATE)
    editing = len(writing) - creating
    said = f"This will create {creating} page" + ("" if creating == 1 else "s")
    if editing:
        said += (
            f" and **overwrite {editing}** that somebody may have edited since "
            f"it was set up"
        )
    print()
    print(f"{said}. None of them carries the generated marker.")
    try:
        return input("Confirm [y/N] ").strip().lower() in ("y", "yes")
    except (EOFError, OSError, KeyboardInterrupt):
        print()
        print("no answer; pass --yes for a run with nobody watching it")
        return False


def _print_plan(run: upload.Run, show_diff: bool) -> None:
    for plan in run.plans:
        if plan.action is upload.Action.SKIP:
            print(f"skip     {plan.title}  -- {plan.reason}")
            continue
        sign = "+" if plan.delta >= 0 else ""
        print(f"{plan.action:8} {plan.title}  {sign}{plan.delta}")
        if plan.action is upload.Action.EDIT:
            print("         already there -- overwriting what somebody may have "
                  "changed")
        if show_diff and plan.current:
            for line in difflib.unified_diff(
                plan.current.splitlines(),
                plan.text.splitlines(),
                lineterm="",
                n=2,
            ):
                print(f"         {line}")
