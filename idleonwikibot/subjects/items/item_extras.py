"""``Module:ItemExtras/data.json``: each item's kind-specific blocks, a list for each kind: set memberships,
cards, stamps, statues, fishing toolkits, golden foods and trap box times.

A card's ``dropSource`` names where its chance comes from where that is not its own monster: the name that
source carries in the item's sources list (``Module:ItemSource/data.json``); its ``dropFormula``, each place the
game rolls the card and the chance there, in words. A stamp's ``effectText`` is the
bonus a reader sees, ``effectCode`` the game's code for it.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.card_rolls import rolls_in_words
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.repos.items import index as items
from idleonwikibot.subjects.items.item_source import presented
from idleonwikibot.views.card_rolls import card_rolls


class CardShown(d.Shown[items.CardEntry]):
    """A card's row, where its chance comes from, and each place the game rolls it."""

    drop_source: str = ""
    drop_formula: str = ""

    @classmethod
    def of(cls, one: items.CardEntry, source: Source, **given: object) -> CardShown:
        chance = one.chance
        found = source.repo(items.ItemSourceRepo).get(one.item) if chance is not None and chance.kind else None
        held = found.sources if found is not None and chance is not None else []
        named = [presented(source, one.item, source_row)[0] for source_row in held
                 if chance is not None and source_row.kind.value == chance.kind
                 and (source_row.kind == SourceKind.Dungeon or source_row.reference == chance.source)]
        return super().of(one, source, drop_source=next(iter(named), ""),
                          drop_formula=rolls_in_words(card_rolls(source.loader, one.item)))


class ItemExtras(d.Subject):
    """The kind-specific blocks of every item, for the Cargo stores ``{{ItemExtras}}`` reads."""

    place = d.Place("Items")

    sets = d.Listed(items.ItemSetEntryRepo, counts={"sets": None})
    cards = d.Listed(items.CardEntryRepo, row=CardShown, counts={"cards": None})
    stamps = d.Listed(items.StampEntryRepo, counts={"stamps": None})
    statues = d.Listed(items.StatueEntryRepo, counts={"statues": None})
    toolkits = d.Listed(items.ToolkitEntryRepo, counts={"toolkits": None})
    golden_foods = d.Listed(items.GoldenFoodEntryRepo, counts={"goldenFoods": None}, under="goldenFoods")
    trap_box_tiers = d.Listed(items.TrapBoxTierRepo, counts={"trapBoxTiers": None}, under="trapBoxTiers")
