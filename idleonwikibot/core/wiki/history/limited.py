"""The periods an item was one of the Gem Shop's Limited Specials, from the shop's stored changes."""

from __future__ import annotations

from collections.abc import Iterable

from idleonwikibot.core.diff.stored_change import Stored
from idleonwikibot.core.wiki.history.shapes import text
from idleonwikibot.core.wiki.history.sources import SLOTS

#: The repository holding the shop's offers.
SHOP = "GemShopItemRepo"
#: A slot's key, and the item it held on each build; ``""`` for none.
type Slot = tuple[str, str, str]


def slots_changed(stored: Stored) -> list[Slot]:
    """The slots the pair gave another item."""
    found: list[Slot] = []
    for repo in stored.diff.repos:
        if repo.name != SHOP:
            continue
        found += [(key, "", text(repo.rows[key], "item")) for key in repo.added if key.startswith(SLOTS)]
        found += [(key, text(repo.rows[key], "item"), "") for key in repo.removed if key.startswith(SLOTS)]
        for row in repo.changed:
            for one in row.fields:
                if row.key.startswith(SLOTS) and one.field == "item":
                    before, after = (side if isinstance(side, str) else "" for side in (one.before, one.after))
                    found.append((row.key, before, after))
    return found


def periods(pairs: Iterable[tuple[str, str, list[Slot]]]) -> dict[str, list[list[str]]]:
    """Each item's periods, newest first, from every pair's ``(old, new, slots)``, oldest first.

    An item two slots hold at once, or that moved slot between two builds, has one period. One already on
    offer in the oldest build is on offer from that build.
    """
    holding: dict[str, set[str]] = {}
    began: dict[str, str] = {}
    found: dict[str, list[list[str]]] = {}
    oldest = ""
    for old, new, slots in pairs:
        oldest = oldest or old
        for key, _before, after in slots:
            if after:
                holding.setdefault(after, set()).add(key)
                began.setdefault(after, new)
        for key, before, _after in slots:
            if before:
                held = holding.setdefault(before, set())
                held.discard(key)
                if not held:
                    found.setdefault(before, []).insert(0, [began.pop(before, oldest), old])
    for item, first in began.items():
        found.setdefault(item, []).insert(0, [first, ""])
    return found
