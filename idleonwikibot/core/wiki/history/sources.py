"""How each build changed the ways of getting an item, from its stored change of ``ItemSourceRepo``.

A source is one line: its kind, its name, and its terms before and after. **A shared drop table is one
source**, named by the monsters that roll it and never by the game's name for it. Sources alike in name and
terms are one line. **A source on both sides says only the terms that differ**, so a side is ``""`` where the
other only gained some. A repository first read in a build is new to the bot, not news about its items.
"""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.diff.data import missing
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.diff.stored_change import Stored
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.history.shapes import Entry, SourceChange, objects, text
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models.enemies.numbers import positional
from idleonwikibot.overrides.constants import wiki_choice

#: The repository holding every item's sources.
SOURCES = "ItemSourceRepo"
#: The Gem Shop slots whose offers are periods (:mod:`limited`), and the kind of source a past offer is.
SLOTS, SPECIAL = "Usables/Limited Specials/", "LimitedSpecial"
#: How many monsters of a shared drop table are named.
NAMED = wiki_choice(3, why="a table many monsters roll is named by its first three")

#: One source's identity: its kind and what tells it from another of the kind.
type Which = tuple[str, str]


def _which(source: Entry) -> Which:
    held = source.get("additional")
    table = text(held, "table") if isinstance(held, dict) else text(source, "table")
    return text(source, "kind"), f"table {table}" if table else text(source, "reference") or text(source, "name")


def _terms(source: Entry, item: Callable[[str], str]) -> str:
    """What the source asks and gives: ``2x (1 in 50)``, ``for 60x Trophy``."""
    held = source.get("additional")
    terms = held if isinstance(held, dict) else source
    said: list[str] = []
    quantity, chance, rolls, cost = (_number(terms.get(one)) for one in ("quantity", "chance", "rolls", "cost"))
    if quantity is not None and not (quantity == 1 and cost is not None):
        said.append(f"{template.inline('Numdisplay', positional(quantity))}x")
    if chance is not None:
        said.append(f"({template.inline('Chancedisplay', positional(chance))})")
    if rolls is not None and rolls != 1:
        said.append(f"{positional(rolls)} rolls")
    if cost is not None:
        said.append(f"for {template.inline('Numdisplay', positional(cost))}x {_currency(terms.get('currency'), item)}".rstrip())
    return " ".join(said)


def _number(value: Json) -> float | None:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def _currency(held: Json, item: Callable[[str], str]) -> str:
    if not isinstance(held, dict):
        return ""
    key = text(held, "item")
    return template.inline("ItemDisplay", item(key)) if key else text(held, "name")


def _grouped(listing: Json, item: Callable[[str], str]) -> dict[Which, tuple[str, list[str]]]:
    """Each source of one side, as its name and terms."""
    names: dict[Which, list[str]] = {}
    terms: dict[Which, list[str]] = {}
    for one in objects(listing):
        if text(one, "kind") == SPECIAL or text(one, "reference").startswith(SLOTS):
            continue
        which = _which(one)
        for held, value in ((names, text(one, "name")), (terms, _terms(one, item))):
            mine = held.setdefault(which, [])
            if value and value not in mine:
                mine.append(value)
    return {which: (_shown(names[which]), terms[which]) for which in names}


def _shown(names: list[str]) -> str:
    more = len(names) - NAMED
    return listed(names) if more <= 1 else listed([*names[:NAMED], f"{more} more"])


def _apart(terms: list[str], other: list[str]) -> str:
    """One side's terms the other side does not have."""
    return ", ".join(one for one in terms if one not in other)


def _changes(before: Json, after: Json, unread: frozenset[str], item: Callable[[str], str]) -> list[SourceChange]:
    old, new = _grouped(before, item), _grouped(after, item)
    fresh = {_which(one) for one in objects(after) if text(one, "origin") in unread}
    found: list[SourceChange] = []
    for which in {**old, **new}:
        was, now = old.get(which), new.get(which)
        if was is not None and now is not None and sorted(was[1]) == sorted(now[1]) or (was is None and which in fresh):
            continue
        named = now or was
        change: SourceChange = {"kind": words(which[0]), "name": named[0] if named else ""}
        if was is not None:
            change["before"] = _apart(was[1], now[1] if now is not None else [])
        if now is not None:
            change["after"] = _apart(now[1], was[1] if was is not None else [])
        if change not in found:
            found.append(change)
    return found


def source_changes(stored: Stored, item: Callable[[str], str]) -> dict[str, list[SourceChange]]:
    """Each item's sources the pair changed, by the item's key; ``item`` names an item by its key."""
    if not stored.rows_before.get(SOURCES):
        return {}
    unread = frozenset(name for name, count in stored.rows_after.items() if count and not stored.rows_before.get(name))
    found: dict[str, list[SourceChange]] = {}
    for repo in stored.diff.repos:
        if repo.name != SOURCES:
            continue
        for key in repo.added:
            found[key] = _changes(None, repo.rows[key].get("sources"), unread, item)
        for key in repo.removed:
            found[key] = _changes(repo.rows[key].get("sources"), None, unread, item)
        for row in repo.changed:
            for one in row.fields:
                if one.field == "sources":
                    before, after = (None if missing(side) else side for side in (one.before, one.after))
                    found[row.key] = _changes(before, after, unread, item)
    return {key: changes for key, changes in found.items() if changes}
