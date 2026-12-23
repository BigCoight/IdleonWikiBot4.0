"""``wiki-upload`` -- put the written pages on the wiki, and not unless told to.

**The upload is never the default, and it asks twice.** It prints what it would
do and stops; the run that actually writes says so on the command line; and then
it says out loud what it is about to publish and waits for a yes. The wiki is
public and an edit is not something anybody undoes in bulk, so the second
question is asked once the count is known rather than before it.
"""

from __future__ import annotations

import argparse
from difflib import unified_diff
from pathlib import Path

from idleonwikibot.core import credentials_file
from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import (
    NotExtracted,
    Resolution,
    add_version,
    resolve,
    sections_for,
)
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.report import AT_THE_TIME
from idleonwikibot.core.wiki import changes, upload
from idleonwikibot.core.wiki.changelog_page import hub
from idleonwikibot.core.wiki.changelog_page.page import written
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.history import pages as history_pages
from idleonwikibot.core.wiki.trees import Tree, root_of, title_of


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    send = subcommands.add_parser(
        "wiki-upload",
        help="Put the written pages on the wiki. Prints the plan and stops "
        "unless --upload is given.",
    )
    add_version(send)
    add_api(send)
    send.add_argument(
        "--tree",
        choices=[Tree.REPO.value, Tree.CHANGES.value],
        default=Tree.REPO.value,
        help="Which written pages to send: `repo` for the entity pages that "
        "`wiki` writes, `changes` for the changelog that `wiki-changes` writes.",
    )
    send.add_argument(
        "--only",
        help="Narrow the run to one name: a directory, a written file, or a "
        "page. Under `--tree changes` those are the category (`Item`), the "
        "repository (`SpecificItemRepo`) and the page (`Items`), and any of "
        "the three is accepted.",
    )
    _add_account(send)
    send.add_argument(
        "--adopt",
        action="store_true",
        help="Overwrite pages that exist without the generated marker, taking "
        "them over. Off by default: a page this project did not write is "
        "left alone and reported.",
    )
    send.add_argument(
        "--yes",
        action="store_true",
        help="Answer the confirmation. For a run with nobody watching it.",
    )
    send.add_argument(
        "--upload",
        action="store_true",
        help="Actually write the pages. Without this nothing is sent.",
    )
    send.add_argument(
        "--diff",
        action="store_true",
        help="Print the full wikitext difference for every page that changes.",
    )
    send.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Stop after this many pages. 0 means all of them.",
    )
    add_exported_root(send)
    add_common(send)
    add_archive_root(send)
    send.set_defaults(handler=run_wiki_upload)


def _add_account(send: argparse.ArgumentParser) -> None:
    """``wiki-upload``'s wiki account: a name, and the file holding its password."""
    send.add_argument(
        "--username",
        help=f"The wiki account. Defaults to ${upload.USER_VAR}, then to the "
        f"credentials file. There is no argument that carries a password.",
    )
    send.add_argument(
        "--credentials",
        type=Path,
        # The resolved default is deliberately not written in: the help text
        # is what `commands --write` puts in the committed docs, and this one
        # is a path under whoever's checkout ran it.
        help=f"A TOML file holding `username` and `password`. Defaults to "
        f"${upload.CREDENTIALS_VAR}, then to `{credentials_file.CREDENTIALS}` in the "
        f"directory holding the checkout. Refused if it sits inside a git "
        f"working tree. A bot password from the wiki's Special:BotPasswords "
        f"belongs here, not a real one.",
    )


def _written_pages(
    root: Path, tree: Tree, version: str, only: str | None
) -> list[tuple[str, str]]:
    """Every page in one tree, by the title it goes to the wiki under.

    Args:
        root: ``wikitext/``, which holds the trees and the records beside them.
        tree: Which tree to walk. **The naming scheme is the tree's**, so a
            caller that did not say which one it wanted could only guess what
            to call what it found.
        version: The build the pages were written from.
        only: One directory, one file, or one page -- **whichever a person
            would type**. The three disagree: under :attr:`Tree.CHANGES` the
            directory is a category (`Item`), the file is the repository
            (`SpecificItemRepo`) and the page is neither (`Items`). Asking for
            one name and getting nothing back, because the tree files things
            under a name the wiki never shows, is a refusal about this
            project's own filing convention.
    """
    if tree is Tree.CHANGES:
        return [
            (title, text)
            for title, text in written(root / tree.value, version)
            + history_pages.written(root / tree.value / history_pages.FOLDER)
            if not only or only in title
        ]
    found: list[tuple[str, str]] = []
    for folder in sorted((root / tree.value).iterdir()):
        if not folder.is_dir():
            continue
        for path in sorted(folder.rglob("*.txt")):
            title = title_of(tree, path, version)
            if only and only not in (
                folder.name,
                path.stem,
                title.rpartition("/")[2],
            ):
                continue
            found.append((title, path.read_text(encoding="utf-8")))
    return found


def _upload_label(args: argparse.Namespace, tree: Tree) -> Resolution:
    """Which build the run is uploading, asked the way this tree allows.

    An entity page is written *from* a build's extracted sections, so
    :func:`sections_for` is the right question and its refusal is a real one.
    A changelog page is not: it is written from two archived captures, and a
    pair re-derived from the archive need never have been extracted at all.
    Asking for sections there would refuse to upload pages that exist.
    """
    archive = Archive(args.archive_root)
    if tree is Tree.CHANGES:
        _found, resolved = resolve(archive, args.version)
        return resolved
    _directory, resolved = sections_for(archive, args.version, args.sections_root)
    return resolved


def _confirmed(question: str) -> bool:
    """Say what is about to be published, and take anything but yes for no.

    ``--upload`` says the run is not a dry run. This asks whether the person who
    typed it still means it **now that the plan is on the screen and the count
    is known** -- which is the moment the two differ, because a run that was
    going to write three pages and turns out to be writing forty is a different
    decision.

    A run with nothing attached to its input -- cron, a pipe, a captured
    stdin -- cannot answer, and an unanswered question about a public edit is a
    no. ``--yes`` is how such a run says it meant to be unattended. An
    interrupt at the prompt is a no for the same reason: somebody watching the
    plan scroll past and reaching for Ctrl-C has answered.
    """
    print()
    print(question)
    try:
        answer = input("Confirm [y/N] ").strip().lower()
    except (EOFError, OSError, KeyboardInterrupt):
        print()
        print("no answer; pass --yes for a run with nobody watching it")
        return False
    return answer in ("y", "yes")


def _about_to_write(
    run: upload.Run, tree: Tree, tree_root: Path, label: str
) -> str:
    """The one sentence the confirmation is answered against.

    Counts what would actually be **written**, not what was considered: a run
    over forty pages that finds two of them changed is uploading two, and a
    question saying forty is a question about the wrong thing.
    """
    writing = [
        one
        for one in run.plans
        if one.action in (upload.Action.CREATE, upload.Action.EDIT)
    ]
    taken = sum(1 for one in writing if one.adopted)
    if tree is Tree.CHANGES:
        pair = changes.read_pair(tree_root)
        about = (
            f"the changes between {pair[0]} and {pair[1]}"
            if pair
            else f"{label}'s changes"
        )
        where = f"under Changelog/{label}"
    else:
        about = f"{label}'s pages"
        where = "to the wiki"
    counted = f"{len(writing)} page" + ("" if len(writing) == 1 else "s")
    said = f"This will upload {about} as {counted} {where}."
    if taken:
        # Its own sentence rather than a second number in the first: somebody
        # about to take over a page they did not write should read that, not
        # infer it.
        carries = "carries" if taken == 1 else "carry"
        said += (
            f"\n{taken} of them {carries} no generated marker and would be "
            f"taken over, because --adopt was given."
        )
    return said


def run_wiki_upload(args: argparse.Namespace) -> int:
    tree = Tree(args.tree)
    try:
        resolved = _upload_label(args, tree)
    except (MissingArtefact, NotExtracted) as error:
        return fail(error)

    root = generated_files.place(root_of(args.exported_root / resolved.label))
    tree_root = root / tree.value
    refused = _refused(tree, tree_root, resolved.label)
    if refused:
        return fail(refused)

    # A changelog sends its data page, then the page drawing it: written once,
    # one module call. Module:Changelog itself is a presentation page, created
    # with `wiki-pages` before the first build's page is sent.
    pages = _written_pages(root, tree, resolved.label, args.only)
    if args.limit:
        pages = pages[: args.limit]
    if not pages:
        narrowed = f" matching {args.only!r}" if args.only else ""
        return fail(f"no pages under {tree_root}{narrowed}")

    wiki = Wiki(api_for(args.api))
    try:
        oversized = hub.oversized(wiki, resolved.label, pages) if tree is Tree.CHANGES else []
        if oversized:
            return fail("would not render; split it with an online `wiki-changes`:\n    " + "\n    ".join(oversized))
        run = _planned(wiki, root, tree, resolved.label, pages, args.adopt)
    except WikiError as error:
        return fail(error)

    _print_plan(run, args.diff)
    if not args.upload:
        print()
        print("dry run -- nothing was sent. Pass --upload to write these pages.")
        upload.write_manifest(tree_root, resolved.label, run)
        return 0

    if not args.yes and not _confirmed(
        _about_to_write(run, tree, tree_root, resolved.label)
    ):
        print("cancelled -- nothing was sent.")
        # One rather than `fail`'s two: nothing went wrong. A person was asked
        # and said no, and a script wrapping this can tell that apart from a
        # wiki that would not answer.
        return 1
    return _sent(wiki, run, args, root, tree_root, resolved.label)


def _refused(tree: Tree, tree_root: Path, label: str) -> str:
    """Why the written tree may not be sent, or nothing."""
    if not tree_root.is_dir():
        wrote = "wiki" if tree is Tree.REPO else "wiki-changes"
        return f"nothing written at {tree_root}; run `{wrote}` first"
    if tree is Tree.CHANGES and changes.read_mode(tree_root) == AT_THE_TIME:
        # **A patch note is about the game, and this tree is not.** Compared
        # at-the-time, the two builds' artefacts were written by code months
        # apart, so every model this project has changed in between reads as
        # something the game did: on 1.20d -> 1.21 that is eleven whole pages,
        # including all 232 bubbles and all 273 cards.
        #
        # Refused rather than warned. The mode is recorded in the tree itself
        # and the reader of a published page has no way to know, so this is the
        # last point at which anything can tell.
        return (
            f"{tree_root} was compared using {AT_THE_TIME}, so its pages report "
            f"this project's own model changes as the game's. Re-derive both "
            f"builds before publishing:\n"
            f"    python -m idleonwikibot wiki-changes <old> {label}"
        )
    return ""


def _planned(
    wiki: Wiki, root: Path, tree: Tree, label: str, pages: list[tuple[str, str]], adopt: bool
) -> upload.Run:
    """What sending each page would do, the wiki asked only where the answer could matter.

    Raises:
        WikiError: When the wiki does not answer.
    """
    run = upload.Run()
    omitted = upload.omitted_pages(root)
    # A JSON page (the data page, the History's slices) is data: a marker would make it invalid JSON.
    changelog = tree is Tree.CHANGES
    ownership = {title: hub.ownership(title, label) if changelog else upload.Ownership.OWNED for title, _text in pages}
    for title, text in pages:
        why = omitted.get(title, "")
        sent = upload.last_sent(root, title)
        # The wiki is asked about a page only when the answer could change
        # what happens to it. A page that is not for the wiki, and one whose
        # text has not moved since it was last sent, are both settled here.
        current = (
            None
            if why or (sent is not None and sent == upload.sent_text(text, label, ownership[title]))
            else wiki.read(title)
        )
        run.plans.append(
            hub.switch_plan(title, text, current, label) or upload.plan_page(
                title,
                text,
                current,
                label,
                sent=sent,
                omitted=why,
                adopt=adopt,
                ownership=ownership[title],
            )
        )
    return run


def _sent(
    wiki: Wiki, run: upload.Run, args: argparse.Namespace, root: Path, tree_root: Path, label: str
) -> int:
    """Log in and write each page the plan creates or edits; the manifest records the run."""
    try:
        username, password = upload.credentials(args.username, args.credentials)
    except credentials_file.CredentialsProblem as error:
        return fail(error)
    if not username:
        return fail(
            f"no wiki account: pass --username, set ${upload.USER_VAR}, or put "
            f"`username` in {args.credentials or credentials_file.credentials_home()}"
        )
    if not password:
        return fail(
            f"no wiki password: set ${upload.PASSWORD_VAR}, or put `password` "
            f"in {args.credentials or credentials_file.credentials_home()}"
        )

    try:
        wiki.log_in(username, password)
        for plan in run.plans:
            if plan.action not in (upload.Action.CREATE, upload.Action.EDIT):
                continue
            wiki.edit(plan.title, plan.text, f"Generated from {label}")
            upload.record_sent(root, plan.title, plan.text)
            print(f"  {plan.action} {plan.title}")
    except WikiError as error:
        # A failure stops the run rather than carrying on: the next page is not
        # more likely to work, and half an upload is the state nobody can reason
        # about afterwards.
        upload.write_manifest(tree_root, label, run)
        return fail(error)

    run.uploaded = True
    print(f"written to {upload.write_manifest(tree_root, label, run)}")
    return 0


def _print_plan(run: upload.Run, show_diff: bool) -> None:
    counted = run.counted()
    for plan in run.plans:
        if plan.action in (upload.Action.SKIP, upload.Action.OMIT):
            continue
        sign = "+" if plan.delta >= 0 else ""
        size = "" if plan.action is upload.Action.REFUSE else f"  {sign}{plan.delta}"
        print(f"{plan.action:8} {plan.title}{size}")
        if plan.action is upload.Action.REFUSE:
            print("         page exists and is not marked as generated -- left alone")
        if plan.adopted:
            print("         page exists without the marker -- taken over by --adopt")
        if show_diff and plan.action is upload.Action.EDIT:
            for line in unified_diff(
                plan.current.splitlines(),
                plan.text.splitlines(),
                "on the wiki",
                "ours",
                lineterm="",
            ):
                print(f"    {line}")
    print()
    print(
        "  ".join(
            f"{count} {action}" for action, count in sorted(counted.items())
        )
        or "nothing to do"
    )
