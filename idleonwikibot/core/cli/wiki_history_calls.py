"""``wiki-history-calls`` -- put the History footer's call at the foot of each article.

The History footer (``Template:History``, drawn by ``Module:History``) is called
once, from the last line of every entity and system article: ``{{History|item}}``
on an item's page, ``{{History|enemy}}`` on a monster's, ``{{History}}`` on a
system's. **One History per page**: the footer merges everything filed under the
page's title (an entity's own rows and any system whose article it is), so an
article never holds two calls. This command adds the call where it is missing,
and creates the History subpage (``Spelunking/History``) of each system whose
whole History does not fit its article.

**Which pages, and which kind, are read, never listed by hand.** The pages are
the ones the History index names (``Module:History/data.json``, written by
``wiki-changes``, which files a system under the article its title redirects
to). An entity's kind is the index's, and its article must carry one of that
kind's infoboxes (:data:`INFOBOXES`); a system's article that is also an
entity's takes the entity's call, which draws both. An item and a monster
sharing a name are two entities: a monster whose title is an item's page has no
page of its own and is left out. A redirect gets no call.

**One-off edits to the editors' articles**: the call is appended and nothing else
changes; no marker is stamped. Each save is built on the live text and guarded by
its revision: a page that moved since the plan was read is left and listed.
Nothing is sent without ``--upload``, and the run goes in batches by ``--kind``,
each with the maintainer's go. The next build's new entities are added by
running it again.
"""

from __future__ import annotations

import argparse
import re
from collections.abc import Collection, Mapping
from dataclasses import dataclass, field

from idleonwikibot.core.cli.common import add_api, add_exported_root, api_for, fail
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.history import pages
from idleonwikibot.core.wiki.history.subject import SYSTEM
from idleonwikibot.core.wiki.read_client import Revision
from idleonwikibot.core.wiki.trees import Tree, folder_of

#: The infoboxes an entity's own article carries, by the index's kind. A
#: monster's page is an enemy's, a mining or chopping node's, a boss's or a
#: dungeon enemy's.
INFOBOXES = {
    "item": ("ItemInfobox",),
    "enemy": ("EnemyInfobox", "NodeInfobox", "BossInfobox", "InfoDungeonEnemy"),
}
#: An article that calls the footer already, in any form.
CALLED = re.compile(r"\{\{\s*History\s*[|}]")
#: A redirect.
REDIRECT = re.compile(r"^\s*#redirect", re.IGNORECASE)
#: The edit summary, in the wiki's terms.
SUMMARY = "History section from game data"
#: How many planned edits a dry run prints in full.
SHOWN = 5


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    calls = subcommands.add_parser(
        "wiki-history-calls",
        help="Add the History footer's call to the foot of each article the History index names.",
    )
    calls.add_argument("version", help="The build whose written History index names the pages, e.g. 1.23.")
    calls.add_argument(
        "--kind", choices=(SYSTEM, *INFOBOXES), required=True,
        help="Which pages this batch edits: system, item or enemy pages.",
    )
    calls.add_argument("--upload", action="store_true", help="Save the edits. Without it, print the plan only.")
    add_api(calls)
    add_exported_root(calls)
    calls.set_defaults(handler=run_wiki_history_calls)


def subpage_title(title: str) -> str:
    """The page drawing every build of a system: ``Spelunking/History``."""
    return f"{title}/History"


def subpage_text(title: str) -> str:
    """What that page holds: the call for its article."""
    return f"{{{{History|page={title}}}}}\n"


def call(kind: str) -> str:
    """The footer's call for a kind of page."""
    return "{{History}}" if kind == SYSTEM else f"{{{{History|{kind}}}}}"


def entity_kind(text: str) -> str:
    """The kind of entity an article is, by its infobox, or ``""`` for none."""
    for kind, boxes in INFOBOXES.items():
        if re.search(r"\{\{\s*(" + "|".join(boxes) + r")\s*[|}]", text):
            return kind
    return ""


def with_call(text: str, kind: str) -> str:
    """``text`` with ``kind``'s call as its last line."""
    return text.rstrip() + "\n" + call(kind) + "\n"


@dataclass
class Plan:
    """What one batch does: each page's call, and every page left with why."""

    edits: dict[str, str] = field(default_factory=dict)
    left: dict[str, list[str]] = field(default_factory=dict)

    def leave(self, why: str, title: str) -> None:
        self.left.setdefault(why, []).append(title)


def plan(index: Mapping[str, Collection[str]], kind: str, live: Mapping[str, Revision | None]) -> Plan:
    """The batch for one kind, from the pages' live text."""
    found = Plan()
    for title in sorted(index.get(kind, ())):
        revision = live.get(title)
        if revision is None:
            found.leave("missing", title)
        elif REDIRECT.match(revision.text):
            found.leave("redirect", title)
        elif CALLED.search(revision.text):
            found.leave("called already", title)
        else:
            entity = entity_kind(revision.text)
            if kind == SYSTEM:
                # A system's article that is also an entity's takes the entity's
                # call, which draws both: one History per page.
                found.edits[title] = call(entity if title in index.get(entity, ()) else kind)
            elif entity == kind:
                found.edits[title] = call(kind)
            else:
                found.leave("other infobox", title)
    return found


def run_wiki_history_calls(args: argparse.Namespace) -> int:
    root = generated_files.place(folder_of(args.exported_root / args.version, Tree.CHANGES) / pages.FOLDER)
    index = pages.article_titles(root)
    if not index:
        return fail(f"no History at {root}: run wiki-changes <old> {args.version} first")
    wiki = Wiki(api_for(args.api))
    try:
        live = wiki.revisions(sorted(index.get(args.kind, ())))
        batch = plan(index, args.kind, live)
        subpages = [subpage_title(title) for title in sorted(index.get(SYSTEM, ()))] if args.kind == SYSTEM else []
        missing_subpages = [title for title, one in wiki.revisions(subpages).items() if one is None] if subpages else []
    except WikiError as error:
        return fail(error)
    print(f"edit: {len(batch.edits)} page(s)")
    for why, titles in batch.left.items():
        print(f"{why}: {len(titles)}")
    for title, wanted in list(batch.edits.items())[:SHOWN]:
        revision = live[title]
        last = (revision.text.rstrip().splitlines() or [""])[-1] if revision else ""
        print(f"  {title}: + {wanted}  (last line now: {last[:80]!r})")
    for title in missing_subpages:
        print(f"  create {title}: {subpage_text(title.rpartition('/')[0]).strip()}")
    if not args.upload:
        print(f"Dry run: {len(batch.edits)} edit(s), {len(missing_subpages)} subpage(s); nothing was sent.")
        return 0
    username, password = upload.credentials(None, None)
    if not (username and password):
        return fail(f"no wiki account: set ${upload.USER_VAR} and ${upload.PASSWORD_VAR}")
    wiki.log_in(username, password)
    return _send(wiki, batch, live, missing_subpages)


def _send(wiki: Wiki, batch: Plan, live: Mapping[str, Revision | None], subpages: list[str]) -> int:
    saved, moved = 0, []
    for title, wanted in batch.edits.items():
        base = live[title]
        assert base is not None
        now = wiki.revisions([title]).get(title)
        if now is None or now.revid != base.revid or CALLED.search(now.text):
            moved.append(title)
            continue
        wiki.edit(title, now.text.rstrip() + "\n" + wanted + "\n", SUMMARY)
        saved += 1
    for title in subpages:
        if wiki.revisions([title]).get(title) is None:
            wiki.edit(title, subpage_text(title.rpartition("/")[0]), SUMMARY)
            saved += 1
    print(f"saved {saved}; moved since read, left: {len(moved)}")
    for title in moved:
        print(f"  moved: {title}")
    return 0 if not moved else 1
