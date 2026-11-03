"""``Module:ItemUses/data.json``: everything an item is spent on, one row per use (`ItemUseEntryRepo`).

The wiki's ``{{Usedin}}`` answered this with a compound query run on every item page; a stored table is
asked once. ``repository`` is provenance, as ``origin`` is on the sources: a row saying ``AnvilRecipeRepo``
is a row whose evidence can be found again."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.repos.items import index as items


class ItemUses(d.Subject):
    """Every use of every item, for the Cargo store ``{{Usedin}}`` reads."""

    place = d.Place("Items")

    uses = d.Listed(items.ItemUseEntryRepo, counts={"items": items.ItemUsageRepo, "uses": None})
