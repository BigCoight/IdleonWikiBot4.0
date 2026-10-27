"""Reading the wiki's own prose off the pages this project writes.

The game ships an NPC's dialogue and a monster's health. It does not ship the
sentence saying where the NPC stands or how a boss is summoned, and that prose
was written by people on the wiki. What this project holds of it was scraped
once into a cache years ago, so **that copy is older than the wiki's by
construction** and this reads the live pages to find out by how much.

**Nothing here writes to the wiki, and nothing here logs in.** The client can do
both; this uses one method of it, and the account path is not reached.

**One request at a time, fifty pages at a time, and every page cached.** A
second run costs nothing, and a run that dies at page two thousand starts again
where it stopped rather than at the beginning. The pause between requests is
there because this is somebody else's server.

**A page's prose is one parameter of one template call**, and which call it is
depends on what the page is about -- an NPC's paragraph is in ``{{npc}}``, a
monster's in ``{{InfoEnemy}}``, an item's in ``{{InfoItem}}``. An NPC page
carries a second kind besides: one note per quest, inside the ``{{Quest}}`` row
that quest gets in the table.

**A page that does not exist is not a page with no prose.** It is a page nobody
has written yet, it is counted apart from everything else, and no entry is
recorded for it -- an empty entry would claim somebody looked and found nothing
to say.
"""

from __future__ import annotations

import json
import time
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field
from enum import StrEnum
from hashlib import sha256
from pathlib import Path

from idleonwikibot.core.wiki import parse
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.prose import for_npc
from idleonwikibot.core.wiki.read_client import BATCH
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo

#: Seconds between requests. Not a rate limit anybody imposed -- it is what
#: being a guest on somebody's wiki costs, and sixty requests at this pace is a
#: minute.
PAUSE = 1.0

#: Which template call carries a page's paragraph, by the section of the prose
#: file that page's repository writes into. A page whose call is not here has
#: no prose to read: `DropTableRepo`'s pages carry no ``notes`` parameter at
#: all, and the three single-page repositories are filed under names that are
#: not wiki page titles.
INFOBOX = {"npc": "npc", "item": "InfoItem", "enemy": "InfoEnemy"}

#: The template one row of an NPC's quest table is written as. Only NPC pages
#: have one, and the note lives inside the row rather than beside the page.
QUEST = "Quest"

#: What a page redirecting somewhere else opens with, in either case.
REDIRECT = "#REDIRECT"


class Outcome(StrEnum):
    """What reading one page produced."""

    READ = "read"
    #: The page does not exist. A page to create, and not a difference.
    MISSING = "missing"
    #: The title points somewhere else. Its prose belongs to the other page.
    REDIRECT = "redirect"
    #: The page exists and carries no call of the kind this page is about.
    NO_INFOBOX = "no infobox"
    #: The wiki would not answer for this title at all.
    UNANSWERED = "unanswered"
    #: The page holds a template call whose braces never close.
    UNREADABLE = "unreadable"


@dataclass(frozen=True, slots=True)
class PageProse:
    """The prose one page carries, as the page writes it."""

    #: The paragraph under the infobox. **None where the call has no ``notes``
    #: parameter at all**, which is a different claim from an empty one.
    notes: str | None
    #: Quest title to its note **exactly as the page writes it**, for the quest
    #: rows the page has, and None for a row whose call has no ``notes``
    #: parameter. Empty for every page that is not an NPC's.
    #:
    #: The value is kept unchanged, blanks included, because a blank is not one
    #: answer: an empty one says somebody looked and had nothing to say, and a
    #: single space says nobody has written one. Both are on live pages and
    #: they render differently.
    quests: dict[str, str | None] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Target:
    """One page to read, and what its prose would be filed under."""

    #: The section of the prose file: ``npc``, ``item`` or ``enemy``.
    section: str
    #: The key that section is keyed by -- an NPC's name, a thing's internal
    #: name. Never the page title: two items have shared a display name.
    key: str
    #: The page on the wiki.
    title: str


@dataclass(frozen=True, slots=True)
class Read:
    """One target, and what came back for it."""

    target: Target
    outcome: Outcome
    prose: PageProse | None = None
    #: Why the page could not be read, for the outcomes that have a reason.
    reason: str = ""


def targets_for(source: Source, only: str | None = None) -> list[Target]:
    """Every page with prose to read, for one version.

    Args:
        source: The version's repositories.
        only: One section name, to read just that kind.

    Raises:
        KeyError: If ``only`` names a section nothing carries prose for. An
            empty run would read as "the wiki has none of this".
    """
    if only is not None and only not in INFOBOX:
        raise KeyError(f"No prose is read for {only}; try one of {sorted(INFOBOX)}")
    found: list[Target] = []
    if only in (None, "npc"):
        for _key, npc in source.repo(NpcRepo).items():
            name = str(npc.name)
            found.append(Target("npc", name, for_npc(name).title))
    if only in (None, "item"):
        for _key, item in source.repo(ItemRepo).items():
            title = str(item.display_name or item.internal_name)
            found.append(Target("item", item.internal_name, title))
    if only in (None, "enemy"):
        for _key, enemy in source.repo(EnemyRepo).items():
            title = str(enemy.display_name or enemy.internal_name)
            found.append(Target("enemy", enemy.internal_name, title))
    return found


@dataclass(frozen=True, slots=True)
class Cache:
    """Pages already fetched, one file per title.

    A title is not a filename -- it holds slashes, colons and quotes -- so the
    file is named by a digest of it and holds the title back, which keeps the
    directory readable by a person who opens one.
    """

    root: Path

    def path_of(self, title: str) -> Path:
        return self.root / f"{sha256(title.encode('utf-8')).hexdigest()[:16]}.json"

    def get(self, title: str) -> tuple[str | None] | None:
        """What was fetched for this title, wrapped, or None if nothing was.

        The answer is wrapped in a one-tuple because the answer itself may be
        None: a page that does not exist is a fetch that succeeded, and telling
        it apart from a page nobody has fetched is the whole job here.
        """
        path = self.path_of(title)
        if not path.is_file():
            return None
        held = json.loads(path.read_text(encoding="utf-8"))
        text: str | None = held["text"]
        return (text,)

    def put(self, title: str, text: str | None) -> None:
        self.root.mkdir(parents=True, exist_ok=True)
        self.path_of(title).write_text(
            json.dumps({"title": title, "text": text}, ensure_ascii=False),
            encoding="utf-8",
        )


def read_pages(
    wiki: Wiki,
    targets: Sequence[Target],
    cache: Cache,
    *,
    pause: float = PAUSE,
    say: Callable[[str], None] | None = None,
) -> list[Read]:
    """Read every target's page and pull its prose out.

    Pages already in the cache cost no request. What is left is asked for
    :data:`~idleonwikibot.core.wiki.read_client.BATCH` at a time, one request at a
    time, and each answer is cached as it arrives, so a run that fails part way
    through has kept everything it read.

    Args:
        wiki: The client. Only its read is used.
        targets: What to read. Two targets may share a page and are asked once.
        cache: Where fetched pages are kept between runs.
        pause: Seconds between requests.
        say: Called with a line of progress per request, if given.

    Returns:
        One :class:`Read` per target, in the order the targets were given.
    """
    held: dict[str, str | None] = {}
    unanswered: set[str] = set()
    wanted = [one.title for one in targets]
    for title in dict.fromkeys(wanted):
        found = cache.get(title)
        if found is not None:
            held[title] = found[0]
    outstanding = [one for one in dict.fromkeys(wanted) if one not in held]
    for at in range(0, len(outstanding), BATCH):
        batch = outstanding[at : at + BATCH]
        answered = wiki.read_many(batch)
        for title in batch:
            if title not in answered:
                unanswered.add(title)
                continue
            cache.put(title, answered[title])
            held[title] = answered[title]
        if say is not None:
            say(f"read {min(at + BATCH, len(outstanding))} of {len(outstanding)}")
        if at + BATCH < len(outstanding) and pause:
            time.sleep(pause)
    return [_read_one(one, held, unanswered) for one in targets]


def _read_one(
    target: Target, held: dict[str, str | None], unanswered: set[str]
) -> Read:
    if target.title in unanswered:
        return Read(target, Outcome.UNANSWERED, reason="the wiki gave no answer")
    text = held.get(target.title)
    if text is None:
        return Read(target, Outcome.MISSING)
    if text.lstrip().upper().startswith(REDIRECT):
        return Read(target, Outcome.REDIRECT, reason=text.strip())
    try:
        found = prose_of(text, target.section)
    except parse.Unbalanced as error:
        return Read(target, Outcome.UNREADABLE, reason=str(error))
    if found is None:
        return Read(target, Outcome.NO_INFOBOX)
    return Read(target, Outcome.READ, prose=found)


def prose_of(text: str, section: str) -> PageProse | None:
    """The prose one page carries, or None where it has no infobox at all.

    Args:
        text: The page's wikitext.
        section: Which kind of page it is, keying :data:`INFOBOX`.

    Raises:
        Unbalanced: If a template call on the page never closes.
        KeyError: If the section carries no prose.
    """
    found = parse.calls(text, INFOBOX[section])
    if not found:
        return None
    return PageProse(
        notes=parse.parameters(found[0]).get("notes"),
        quests=_quest_notes(text) if section == "npc" else {},
    )


def _quest_notes(text: str) -> dict[str, str | None]:
    """One note per quest row, by the quest's title as the page writes it.

    A row without a name is skipped rather than filed under an empty title: the
    name is what joins the row to the game's own quest, and a row that has lost
    it cannot be matched to anything.
    """
    found: dict[str, str | None] = {}
    for body in parse.calls(text, QUEST):
        written = parse.parameters(body)
        name = written.get("name", "").strip()
        if name:
            found[name] = written.get("notes")
    return found


def counted(reads: Iterable[Read]) -> dict[Outcome, int]:
    """How many pages each outcome accounts for."""
    tally: dict[Outcome, int] = {}
    for one in reads:
        tally[one.outcome] = tally.get(one.outcome, 0) + 1
    return tally
