"""An item's History."""

from __future__ import annotations

from idleonwikibot.core.wiki.history.subject import HistorySubject


class ItemHistory(HistorySubject):
    """Every item's article. Items has no History of its own: thousands of items' changes are no page to read."""

    kind = "item"
    system = "Items"
    drawn = False
