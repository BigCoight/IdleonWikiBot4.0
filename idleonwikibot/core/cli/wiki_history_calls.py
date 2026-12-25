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
the ones the History index names (written by ``wiki-changes``). An entity's kind
is the index's, and its article carries that kind's infobox (:data:`INFOBOXES`;
a class's article has none). An article that is both a system's and an entity's
takes the entity's call where it carries that infobox (a class's article, which
has none, the class's), and the footer draws both. An item and a monster
sharing a name are two entities and one article: the one whose infobox it
carries. A redirect gets no call. Every page left is listed with why.

**One-off edits to the editors' articles**: the call is appended and nothing else
changes; no marker is stamped. Each save is built on the live text and guarded by
its revision: a page that moved since the plan was read is left and listed.
Nothing is sent without ``--upload``; ``--kind`` sends one batch. A run resumes
where the last stopped (a page that calls the footer is left), so the next
build's new entities are added by running it again.
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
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
    "npc": ("NPCInfobox",),
}
#: The kind whose articles carry no infobox of their own.
CLASS = "class"
KINDS = (SYSTEM, CLASS, *INFOBOXES)
#: An article that calls the footer already, in any form.
CALLED = re.compile(r"\{\{\s*[Hh]istory\s*[|}]")
#: A redirect.
REDIRECT = re.compile(r"^\s*#redirect\s*:?\s*\[\[([^\]|]*)", re.IGNORECASE)
#: The edit summary, in the wiki's terms.
SUMMARY = "History section from game data"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    calls = subcommands.add_parser(
        "wiki-history-calls",
        help="Add the History footer's call to the foot of each article the History index names.",
    )
    calls.add_argument("version", help="The build whose written History index names the pages, e.g. 1.23.")
    calls.add_argument(
        "--kind", choices=KINDS,
        help="Edit only the pages taking this kind's call. Without it, every page.",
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


def with_call(text: str, wanted: str) -> str:
    """``text`` with the call ``wanted`` as its last line."""
    return text.rstrip() + "\n" + wanted + "\n"


@dataclass
class Plan:
    """What one run does: each page's call, and every page left with why."""

    edits: dict[str, str] = field(default_factory=dict)
    left: dict[str, list[str]] = field(default_factory=dict)

    def leave(self, why: str, title: str) -> None:
        self.left.setdefault(why, []).append(title)


def decided(index: Mapping[str, Collection[str]], title: str, text: str) -> tuple[str, str]:
    """The kind of call an article takes, or ``""`` and why it takes none."""
    if found := REDIRECT.match(text):
        return "", f"redirects to {found[1].strip()}"
    if CALLED.search(text):
        return "", "called already"
    entity = entity_kind(text)
    if title in index.get(entity, ()):
        return entity, ""
    if title in index.get(CLASS, ()) and not entity:
        return CLASS, ""
    if title in index.get(SYSTEM, ()):
        return SYSTEM, ""
    return "", f"the article is another kind's ({entity})" if entity else "no infobox"


def plan(index: Mapping[str, Collection[str]], live: Mapping[str, Revision | None], only: str | None = None) -> Plan:
    """One call for each article the index names, from the pages' live text.

    ``only`` keeps the calls of one kind, and the pages left of those filed under it.
    """
    found = Plan()
    for title in sorted({title for titles in index.values() for title in titles}):
        revision = live.get(title)
        kind, why = decided(index, title, revision.text) if revision else ("", "no article")
        if only and only != kind and (kind or title not in index.get(only, ())):
            continue
        if kind:
            found.edits[title] = call(kind)
        else:
            found.leave(why, title)
    return found


def run_wiki_history_calls(args: argparse.Namespace) -> int:
    root = generated_files.place(folder_of(args.exported_root / args.version, Tree.CHANGES) / pages.FOLDER)
    index = pages.article_titles(root)
    if not index:
        return fail(f"no History at {root}: run wiki-changes <old> {args.version} first")
    wiki = Wiki(api_for(args.api))
    try:
        live = wiki.revisions(sorted({title for titles in index.values() for title in titles}))
        batch = plan(index, live, args.kind)
        subpages = [subpage_title(title) for title in batch.edits if title in index.get(SYSTEM, ())]
        missing_subpages = [title for title, one in wiki.revisions(subpages).items() if one is None] if subpages else []
    except WikiError as error:
        return fail(error)
    for title, wanted in batch.edits.items():
        print(f"  {title}: {wanted}")
    for title in missing_subpages:
        print(f"  create {title}: {subpage_text(title.rpartition('/')[0]).strip()}")
    for why, titles in sorted(batch.left.items()):
        print(f"left, {why}: {len(titles)}")
        for title in titles:
            print(f"  {title}")
    for wanted, count in sorted(Counter(batch.edits.values()).items()):
        print(f"{wanted}: {count}")
    if not args.upload:
        print(f"Dry run: {len(batch.edits)} edit(s), {len(missing_subpages)} subpage(s); nothing was sent.")
        return 0
    username, password = upload.credentials(None, None)
    if not (username and password):
        return fail(f"no wiki account: set ${upload.USER_VAR} and ${upload.PASSWORD_VAR}")
    try:
        wiki.log_in(username, password)
        return _send(wiki, batch, live, missing_subpages)
    except WikiError as error:
        return fail(f"stopped; run again to go on: {error}")


def _send(wiki: Wiki, batch: Plan, live: Mapping[str, Revision | None], subpages: list[str]) -> int:
    saved, moved = 0, []
    for title in subpages:
        wiki.edit(title, subpage_text(title.rpartition("/")[0]), SUMMARY)
        saved += 1
    for title, wanted in batch.edits.items():
        base = live[title]
        assert base is not None
        now = wiki.revisions([title]).get(title)
        if now is None or now.revid != base.revid:
            moved.append(title)
            continue
        wiki.edit(title, with_call(now.text, wanted), SUMMARY, base_revid=now.revid)
        saved += 1
    print(f"saved {saved}; moved since read, left: {len(moved)}")
    for title in moved:
        print(f"  moved: {title}")
    return 0 if not moved else 1
