"""``wiki-publish`` -- an update's changelog, changed subjects and images, sandbox first.

Without a flag it prints each batch's plan: every page it would change, with
the lines removed and added, and sends nothing. ``--sandbox`` writes those pages
under ``User:<account>/sandbox/<build>/`` with one red-and-green ``Changes``
page per batch, and records what it wrote. ``--upload`` runs the batches' own
commands -- ``wiki-upload --tree changes``, ``wiki-update``, ``wiki-files`` --
one after another, stopping at the first that fails, and each only if its
sandbox pass is what would be sent now. :mod:`core.app.publish` says why.

The account and password come from the credentials file beside the checkout,
as for every wiki command; there is no argument that carries a password.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from idleonwikibot.core.app import publish
from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.cli.wiki_data import build_pages
from idleonwikibot.core.cli.wiki_update import log_in
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import data_pages, update_plan
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.data_page import DataPage


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-publish",
        help="Plan, sandbox, or upload a build's changelog, changed subjects and images. "
        "Prints the plan unless --sandbox or --upload is given.",
    )
    command.add_argument("--version", help="Which build. Omit to use the newest capture.")
    command.add_argument(
        "--batch",
        type=_batches,
        default=list(publish.BATCHES),
        metavar="BATCH,BATCH",
        help="Which batches, separated by commas: changelog, subjects, images. Run in "
        "that order whatever order they are given in. Defaults to all three.",
    )
    mode = command.add_mutually_exclusive_group()
    mode.add_argument(
        "--sandbox",
        action="store_true",
        help="Write each changed page and a Changes page under the account's own sandbox.",
    )
    mode.add_argument(
        "--upload",
        action="store_true",
        help="Run each batch's command with --upload, stopping at the first failure. "
        "Refused for a batch whose sandbox pass is not what would be sent now.",
    )
    command.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    add_api(command)
    add_common(command)
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run, username=None, only=None, skip=(), take_over=(), include=())


def _batches(text: str) -> list[str]:
    """Batch names separated by commas or spaces, each checked."""
    named = [one for one in text.replace(",", " ").split() if one]
    try:
        return publish.ordered(named)
    except KeyError as error:
        raise argparse.ArgumentTypeError(str(error)) from error


def run(args: argparse.Namespace) -> int:
    try:
        batches = publish.ordered(args.batch)
        if "subjects" in batches:
            label, owned = build_pages(args)
            data_pages.only_data(owned)
        else:
            _directory, resolved = sections_for(Archive(args.archive_root), args.version, args.sections_root)
            label, owned = resolved.label, []
    except (MissingArtefact, NotExtracted, FileNotFoundError, KeyError, LookupError, data_pages.NotOurs) as error:
        return fail(error)
    wiki = Wiki(api_for(args.api))
    try:
        problem = log_in(wiki, args, required=args.sandbox or args.upload)
        if problem:
            return fail(problem)
        plans = {batch: _plan(wiki, args, batch, label, owned) for batch in batches if batch in publish.SANDBOXED}
    except (WikiError, FileNotFoundError, ValueError) as error:
        return fail(error)
    for plan in plans.values():
        _print_plan(plan)
        publish.write_plan(plan)

    if args.sandbox:
        try:
            for plan in plans.values():
                record = publish.write_sandbox(wiki, plan)
                print(f"{plan.batch}: {len(plan.drafts)} page(s) in the sandbox; change list {record['changes']}")
        except (WikiError, ValueError) as error:
            return fail(error)
        if "images" in batches:
            print("images: no sandbox (File: pages are shared); their plan follows")
            return _images_plan(args, label)
        return 0

    if not args.upload:
        if "images" in batches:
            return _images_plan(args, label)
        print()
        print("nothing was sent. --sandbox writes the sandbox pass; --upload publishes after it.")
        return 0

    passed = _passed(args)
    argvs: list[tuple[str, list[str]]] = []
    try:
        for batch in batches:
            if batch in plans:
                publish.check_sandboxed(plans[batch])
            images = publish.image_pages(label) if batch == "images" else ()
            argvs.append((batch, publish.command_for(batch, label, True, images, passed)))
    except publish.SandboxStale as error:
        return fail(error)
    return publish.run_chain(label, argvs)


def _plan(wiki: Wiki, args: argparse.Namespace, batch: str, label: str,
          owned: list[DataPage]) -> publish.Plan:
    if batch == "changelog":
        return publish.changelog_drafts(wiki, args.exported_root, label)
    live = wiki.revisions([one.title for one in owned])
    entries = [
        update_plan.classify(page, live.get(page.title), label, wiki.account, (), (), ())
        for page in owned
    ]
    return publish.subjects_drafts(entries, label)


def _print_plan(plan: publish.Plan) -> None:
    print(f"== {plan.batch}: {len(plan.drafts)} page(s) would change on {plan.label}")
    for draft in plan.drafts:
        lines = publish.changed_lines(draft)
        removed = sum(1 for kind, _ in lines if kind == "-")
        added = sum(1 for kind, _ in lines if kind == "+")
        state = "new" if draft.old is None else f"-{removed} +{added}"
        print(f"  {draft.title}  ({state}){'  ' + draft.note if draft.note else ''}")
    for one in plan.held:
        print(f"  held: {one}")


def _images_plan(args: argparse.Namespace, label: str) -> int:
    try:
        pages = publish.image_pages(label)
    except publish.SandboxStale as error:
        return fail(error)
    argv = publish.command_for("images", label, False, pages, _passed(args))
    print(f"== images: {' '.join(argv[2:4])} --red-links-from <{len(pages)} sandbox pages>", flush=True)
    return subprocess.call(argv)


def _passed(args: argparse.Namespace) -> list[str]:
    """The wiki and credentials this run was given, for the commands it runs."""
    passed = []
    if args.api:
        passed += ["--api", args.api]
    if args.credentials:
        passed += ["--credentials", str(args.credentials)]
    return passed
