"""``wiki-build-names`` -- move each early build's changelog page to the name the build has now.

The builds from before the renumbering at 1.00 have changelog pages under the
labels they were captured by (``Changelog/EA2.35``); the builds are named
``0.x`` (``overrides/archive/former_labels``). Each page is moved with its
subpages and talk pages, leaving a redirect at every old address.

**Nothing is moved onto a page that exists.** A new name already held by a page,
or a subpage of one, is listed and left for the maintainer. A run resumes: a
page whose old name is a redirect has moved. Nothing is sent without
``--upload``.
"""

from __future__ import annotations

import argparse
from collections.abc import Collection, Mapping
from dataclasses import dataclass, field
from typing import Protocol

from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import changes, upload
from idleonwikibot.core.wiki.changelog_page.titles import page_title
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.read_client import Revision
from idleonwikibot.models.overrides.archive.former_labels import FormerLabelsFile
from idleonwikibot.repos._core.overrides.files import override_file

#: The reason each move is logged with, in the wiki's terms.
REASON = "The build's version number"


class _Commands(Protocol):
    """The command list a parser is added to."""

    def add_parser(self, name: str, *, help: str) -> argparse.ArgumentParser: ...


def add_parser(subcommands: _Commands) -> None:
    command = subcommands.add_parser(
        "wiki-build-names",
        help="Move each early build's changelog page to the name the build has now.",
    )
    command.add_argument("--upload", action="store_true", help="Move the pages. Without it, print the plan only.")
    add_api(command)
    command.set_defaults(handler=run)


def moves() -> dict[str, str]:
    """Each early build's old page title and its new one, in build order."""
    labels = override_file(FormerLabelsFile).labels
    return {page_title(changes.wiki_label(old)): page_title(new) for new, old in labels.items()}


@dataclass
class Plan:
    """The moves one run makes, each with how many subpages go too, and every page left with why."""

    moves: dict[str, tuple[str, int]] = field(default_factory=dict)
    left: dict[str, list[str]] = field(default_factory=dict)

    def leave(self, why: str, title: str) -> None:
        self.left.setdefault(why, []).append(title)


def plan(wanted: Mapping[str, str], live: Mapping[str, Revision | None], titles: Collection[str]) -> Plan:
    """What to move, from the pages' live text and every title under ``Changelog/``."""
    found = Plan()
    for old, new in wanted.items():
        revision = live.get(old)
        below = [title[len(old):] for title in titles if title.startswith(old + "/")]
        if revision is None:
            found.leave("no page to move", old)
        elif revision.text.lstrip().lower().startswith("#redirect"):
            found.leave("moved already", old)
        elif live.get(new) is not None:
            found.leave("new name is taken", f"{old} -> {new}")
        elif any(new + rest in titles for rest in below):
            found.leave("a subpage of the new name is taken", f"{old} -> {new}")
        else:
            found.moves[old] = (new, len(below))
    return found


def run(args: argparse.Namespace) -> int:
    api: str | None = args.api
    send: bool = args.upload
    wiki = Wiki(api_for(api))
    wanted = moves()
    try:
        live = wiki.revisions([*wanted, *wanted.values()])
        batch = plan(wanted, live, set(wiki.titles_from("Changelog/")))
    except WikiError as error:
        return fail(error)
    for old, (new, below) in batch.moves.items():
        print(f"  {old} -> {new}" + (f"  (+{below} subpages)" if below else ""))
    for why, titles in batch.left.items():
        print(f"{why}: {len(titles)}")
        for title in titles:
            print(f"  {title}")
    pages = len(batch.moves) + sum(below for _, below in batch.moves.values())
    if not send:
        print(f"Dry run: {len(batch.moves)} move(s), {pages} page(s) with subpages; nothing was sent.")
        return 0
    username, password = upload.credentials(None, None)
    if not (username and password):
        return fail(f"no wiki account: set ${upload.USER_VAR} and ${upload.PASSWORD_VAR}")
    moved = 0
    try:
        wiki.log_in(username, password)
        for old, (new, _) in batch.moves.items():
            moved += wiki.move(old, new, REASON)
    except WikiError as error:
        print(f"moved {moved} page(s) before stopping")
        return fail(error)
    print(f"moved {moved} page(s)")
    return 0
