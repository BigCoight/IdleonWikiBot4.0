"""An item's History."""

from __future__ import annotations

from idleonwikibot.core.wiki.history.subject import HistorySubject


class ItemHistory(HistorySubject):
    """Every item's article. Items has no History of its own: thousands of items' changes are no page to read."""

    kind = "item"
    system = "Items"
    drawn = False
    #: A place in The Slab is not the item's own change: its joining and leaving are its ``lists``.
    not_about = frozenset({"SlabItemOrderRepo"})
    lists = {"SlabItemOrderRepo": "The Slab"}
