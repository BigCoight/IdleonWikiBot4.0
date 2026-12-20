"""``wiki-update`` -- put the data pages that changed on the wiki, and check the result.

One command after ``update``. It builds every data page, compares each with
the page on the wiki, and with ``--upload`` sends **only the pages that differ**,
re-stores **only those pages' Cargo tables**, purges the articles that show
them, and parses those articles for errors. Without ``--upload`` it prints the
plan and sends nothing.

**Nothing is sent that would break a page.** Before the first write, the
articles showing each page are rendered with its new text in place
(``update_checks.would_break``); a problem one would show that it does not
show now stops the run, the pages and problems named.

**An editor's change is never overwritten.** A page whose newest revision is
not the bot's own stops the run before anything is sent, with every such page
named. ``--skip`` leaves a page out; ``--take-over`` overwrites it, which is a
decision somebody makes for that page.

**A page that read a code fact the build lacks is not sent.** The fact is named; the page
would carry nulls where the fact's values go. ``--accept-missing-facts`` sends one anyway.
**A page that cannot be built is refused and named, and every other page still goes.**
Before the go, every changed page's diff is printed table by table (rows added, removed and
changed), with a flag on any change outside what the run expects.

**A page reading a repository with a problem the previous build did not record is held**,
until the problem is gone or accepted (``send_holds``). **A stale or missing picture index
refuses the run**, naming the command that rebuilds it. Section entries that changed while
no repository reading them changed its export are counted, and those a page reads listed.

**A page on another build is left alone, and so is one that would lose a key.**
A subject may sit on an older build on purpose, and sending it from a newer one
publishes that build's rows too; a page published from another branch holds keys
this checkout cannot build. ``--include`` sends one anyway.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted
from idleonwikibot.core.cli.wiki_data import (
    Run,
    add_build_arguments,
    build_run,
    exported_of,
    report_run,
    write_local,
)
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.update_report import (
    UpdateReport,
    fresh_problems,
    load_report,
    problems_at,
)
from idleonwikibot.core.wiki import (
    data_pages,
    data_tables,
    pacing,
    picture_stamp,
    reads_map,
    send_holds,
    update_checks,
    update_plan,
)
from idleonwikibot.core.wiki import readers as reader_pages
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.update_plan import SENDS, Entry, State

#: The notice a system article carries; a reader that transcludes it is parsed
#: whatever the sample says.
NOTICE_TEMPLATE = "Template:TableNotes"


def _titles(text: str) -> tuple[str, ...]:
    """Page titles separated by commas."""
    return tuple(one.strip() for one in text.split(",") if one.strip())


def add_parser(
    subcommands: argparse._SubParsersAction[argparse.ArgumentParser],
) -> None:
    update = subcommands.add_parser(
        "wiki-update",
        help="Build every data page, compare each with the wiki, and with "
        "--upload send only the ones that changed, re-store their tables, "
        "purge their readers and scan them. Prints the plan otherwise.",
    )
    add_build_arguments(update)
    update.add_argument(
        "--skip",
        type=_titles,
        default=(),
        metavar="TITLE,TITLE",
        help="Leave these data pages alone. Separated by commas.",
    )
    update.add_argument(
        "--take-over",
        type=_titles,
        default=(),
        metavar="TITLE,TITLE",
        help="Overwrite these pages although an editor saved last. Separated by commas.",
    )
    update.add_argument(
        "--include",
        type=_titles,
        default=(),
        metavar="TITLE,TITLE",
        help="Send these pages although the live one is on another build or holds a key this build lacks. Separated by commas.",
    )
    update.add_argument(
        "--accept-missing-facts",
        type=_titles,
        default=(),
        metavar="TITLE,TITLE",
        help="Send these pages although they read a code fact the build lacks. Separated by commas.",
    )
    update.add_argument(
        "--scan-all",
        action="store_true",
        help="Parse every reader after the run, not a sample.",
    )
    add_api(update)
    update.add_argument("--username", help="The wiki account.")
    update.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    update.add_argument(
        "--upload",
        action="store_true",
        help="Actually send. Without this nothing is sent.",
    )
    add_common(update)
    add_archive_root(update)
    update.set_defaults(handler=run_wiki_update)


def log_in(wiki: Wiki, args: argparse.Namespace, required: bool) -> str | None:
    """Log in; the problem as text, or None when logged in or not required.

    A dry run logs in when it can, because the last editor is judged against the
    account; without credentials it still plans, and says it did not check.
    """
    from idleonwikibot.core.wiki import upload

    try:
        username, password = upload.credentials(args.username, args.credentials)
    except upload.CredentialsProblem as error:
        return str(error)
    if not (username and password):
        if required:
            return (
                f"no wiki account: pass --username or set ${upload.USER_VAR}, "
                f"and ${upload.PASSWORD_VAR}"
            )
        return None
    wiki.log_in(username, password)
    return None


def _expected(run: Run, title: str) -> bool:
    """Whether anything the page reads changed between the two builds (True when that is not known)."""
    if run.changed is None or title not in run.built.reads.pages:
        return True
    return reads_map.must_build(run.built.reads, [title], run.changed) != {}


def print_diffs(run: Run, entries: list[Entry]) -> list[str]:
    """Every changed page's diff against the live page; the titles carrying a flag."""
    flagged: list[str] = []
    for one in entries:
        if one.state not in SENDS or one.live is None:
            continue
        changes = update_checks.table_changes(one.live.text, one.page.text)
        flags = update_checks.flags(changes, _expected(run, one.page.title))
        print(f"  diff {one.page.title}")
        for line in update_checks.describe(changes):
            print(f"    {line}")
        for line in flags:
            print(f"    FLAG {line}")
        if flags:
            flagged.append(one.page.title)
    return flagged


def _print_plan(entries: list[Entry]) -> None:
    for state in State:
        group = [one for one in entries if one.state is state]
        if not group:
            continue
        print(f"{state.value}: {len(group)}")
        if state is State.UNCHANGED:
            continue
        for one in group:
            print(f"  {one.page.title}  -- {one.note}")


def _report_checks(run: Run, report: UpdateReport, indexed: str, recorded: dict[str, list[str]]) -> None:
    """The picture index's age, the accepted problems the build no longer records, and the unread entries."""
    print(f"picture index current; the wiki's file list was read {indexed}")
    for line in send_holds.stale_acceptances(recorded, send_holds.accepted()):
        print(f"  STALE accepted problem, no longer recorded: {line}")
    for line in send_holds.unread_lines(report.changed_unread, run.built.reads):
        print(line)


def run_wiki_update(args: argparse.Namespace) -> int:
    try:
        run = build_run(args)
        data_pages.only_data(run.pages)
        exported = exported_of(args)
        indexed = picture_stamp.current(run.label, exported)
        report, fresh = load_report(run.label, exported), fresh_problems(run.label, exported)
    except (
        MissingArtefact,
        NotExtracted,
        FileNotFoundError,
        KeyError,
        LookupError,
        data_pages.NotOurs,
    ) as error:
        return fail(error)
    label, owned = run.label, run.pages
    write_local(args, label, owned, run.built.reads)

    wiki = Wiki(api_for(args.api))
    try:
        problem = log_in(wiki, args, required=args.upload)
        if problem:
            return fail(problem)
        live = wiki.revisions([one.title for one in owned])
        entries = [
            update_plan.classify(
                page,
                live.get(page.title),
                label,
                wiki.account,
                args.skip,
                args.take_over,
                args.include,
            )
            for page in owned
        ]
    except WikiError as error:
        return fail(error)
    holds = send_holds.problem_holds(run.built.reads, [one.title for one in owned], fresh, send_holds.accepted())
    entries = send_holds.held(entries, run.built.broken, args.accept_missing_facts, holds)
    for one in entries:
        if one.state is State.UNCHANGED:
            run.built.reads.synced[one.page.title] = update_plan.content_hash(one.page.text)
    write_local(args, label, owned, run.built.reads)

    who = (
        f"logged in as {wiki.account}"
        if wiki.account
        else "not logged in, so the last editor was NOT checked"
    )
    print(f"build {label}; {len(owned)} data pages; {who}")
    report_run(run, with_facts=False)
    _report_checks(run, report, indexed, problems_at(exported / label) or {})
    _print_plan(entries)
    refused = 1 if run.built.refused or holds else 0

    edited = [one for one in entries if one.state is State.EDITED]
    if edited:
        print()
        print(
            f"STOPPED: {len(edited)} page(s) were last saved by someone other than "
            f"{wiki.account}. Nothing was sent. Look at the change, then --skip or "
            "--take-over each one:"
        )
        for one in edited:
            print(f"  {one.page.title}")
        return 1

    sending = [one for one in entries if one.state in SENDS]
    if not sending:
        print()
        print("nothing has changed; nothing was sent.")
        return refused
    print()
    print_diffs(run, sending)
    if not args.upload:
        print()
        print(f"{len(sending)} page(s) would be sent. Pass --upload to send them.")
        return refused
    try:
        sent = send_pages(wiki, sending, label, args.scan_all)
    except WikiError as error:
        return fail(error)
    if sent == 0:
        for one in sending:
            run.built.reads.synced[one.page.title] = update_plan.content_hash(one.page.text)
        write_local(args, label, owned, run.built.reads)
    return sent  # a held or refused page is named in the plan; it fails no page that was sent


def _readers_to_check(
    wiki: Wiki, entry: Entry, readers: list[str], system: set[str], scan_all: bool
) -> list[str]:
    """The readers of a page to render: those its changed rows reach and no others, or all of them with ``--scan-all``.

    A page with no live text to compare with (a new page) has no changed rows, so it is checked
    the way every reader once was: the system articles and a sample.
    """
    if scan_all or entry.live is None:
        return update_checks.chosen(readers, system & set(readers), scan_all)
    return update_checks.affected(readers, entry.live.text, entry.page.text, _item_names(wiki),
                                  lambda pages: update_checks.read_in_batches(wiki, pages))


def _item_names(wiki: Wiki) -> dict[str, str]:
    """Item ids to the names of their pages, from the Item data page as it stands."""
    try:
        items = json.loads(wiki.read("Module:Item/data.json") or "{}").get("items", [])
    except ValueError:
        return {}
    return {str(one["internalName"]): str(one["name"]) for one in items if "internalName" in one and "name" in one}


def send_pages(wiki: Wiki, sending: list[Entry], label: str, scan_all: bool) -> int:
    filled = data_tables.filled_by_data_page()
    system = set(wiki.embedded_in(NOTICE_TEMPLATE, "0"))
    lookups = reader_pages.Lookups(wiki)
    readers: dict[str, list[str]] = {}
    # The readers each page's changed rows reach, worked out once: rendered before the send,
    # and the only ones purged after it.
    reached: dict[str, list[str]] = {}
    # Each reader rendered with the new data first: nothing is sent where a page would break.
    broken: dict[str, list[str]] = {}
    print(f"checking {len(sending)} page(s) before sending: readers, the ones the change reaches, their renders",
          flush=True)
    for at, one in enumerate(sending, start=1):
        title = one.page.title
        started = time.monotonic()
        readers[title] = reader_pages.readers_of(wiki, title, filled.get(title, set()), lookups)
        listed = time.monotonic()
        reached[title] = _readers_to_check(wiki, one, readers[title], system, scan_all)
        chosen = time.monotonic()
        would = update_checks.would_break(wiki, one.page, reached[title])
        broken |= {f"{page} (with the new {title})": problems for page, problems in would.items()}
        print(f"  [{at}/{len(sending)}] {title}: {len(readers[title])} readers ({listed - started:.0f} s), "
              f"{len(reached[title])} reached ({chosen - listed:.0f} s), rendered ({time.monotonic() - chosen:.0f} s)"
              f"{f', {len(would)} would break' if would else ''}", flush=True)
    if broken:
        print(f"STOPPED: {len(broken)} page(s) would show a new problem with the new data; nothing was sent:")
        for title, found_problems in broken.items():
            print(f"  {title}: {', '.join(found_problems)}")
        return 1
    sent: list[str] = []
    for one in sending:
        page = one.page
        now = wiki.revisions([page.title])[page.title]
        before = one.live.revid if one.live else None
        if (now.revid if now else None) != before:
            print(
                f"  {page.title} moved while the run was working; stopped",
                file=sys.stderr,
            )
            return 1
        wiki.edit(
            page.title,
            page.text,
            f"Generated from {label}",
            content_model=page.content_model,
        )
        sent.append(page.title)
        print(f"  wrote {page.title}")
        module = page.title.removesuffix(data_pages.DATA_SUFFIX)
        for stored in wiki.stored_by(module):
            if wiki.null_edit(stored, f"Re-storing rows from {label}"):
                print(f"    re-stored {stored}")

    # Only the pages the changed rows reach are purged. Saving a data page already makes the wiki
    # re-render every page that reads it, in its own time; purging all of them at once (thousands for
    # Module:ItemSource/data.json) re-renders the wiki in one burst and pins its server.
    shown = sorted(set().union(*(set(readers[title]) for title in sent)))
    checked = sorted(set().union(*(set(reached[title]) for title in sent)))
    purged = wiki.purge(checked)
    print(f"purged {purged} of the {len(checked)} articles the changed rows reach "
          f"({len(shown)} read these pages; the wiki refreshes the rest itself)")
    bad = update_checks.scan(wiki, checked)
    print(f"parsed {len(checked)} of {len(shown)}; {len(bad)} with a problem")
    print(f"pacing waited {pacing.WAITED['write']:.0f} s between writes and "
          f"{pacing.WAITED['render']:.0f} s between renders")
    for title, found in bad.items():
        print(f"  {title}: {', '.join(found)}")
    return 1 if bad else 0
