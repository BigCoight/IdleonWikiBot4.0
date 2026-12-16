"""Each card's chance as a card list shows it: its drop chance, else its other sources'."""

from __future__ import annotations

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.cards.card_chance import CardChance
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_drop_chance_repo import (
    CARD_PREFIX,
    CardDropChanceRepo,
)
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo

#: The kinds of source that give a card every time they give it: the game's code handing it over.
CERTAIN = frozenset({SourceKind.Code})


class CardChanceRepo(Repository[CardChance]):
    """Every card's chance, keyed by the card item's internal name (`CardChance`).

    `CardDropChanceRepo`'s chance where it has one (the card's own monster, another drop list, a
    fishing pool, a dungeon). Otherwise, from the card's sources (`ItemSourceRepo`): a certain one
    (`CERTAIN`, stating no chance) first, then the highest chance stated, then the first source with
    none, so a list draws no card without where it comes from.
    """

    sections = ()
    place = Place("Cards", plumbing=True)

    cards: CardRepo
    drops: CardDropChanceRepo
    sources: ItemSourceRepo

    def build(self) -> None:
        for key, _card in self.cards.items():
            item = f"{CARD_PREFIX}{key}"
            held = self.drops.get(item)
            if held is not None:
                self.add(item, CardChance(chance=held.drop_chance, kind=str(held.source_kind), source=str(held.source)))
                continue
            found = self.sources.get(item)
            ways = list(found.sources) if found is not None else []
            if ways:
                self.add(item, _best(ways))



def _best(ways: list[ItemSource]) -> CardChance:
    """The way a card list shows: a certain source, else the highest chance, else the first source."""
    certain = next((one for one in ways if one.kind in CERTAIN and one.chance is None), None)
    if certain is not None:
        return CardChance(chance=1, kind=certain.kind.value, source=certain.reference)
    chanced = [one for one in ways if one.chance is not None and float(one.chance) > 0]
    if chanced:
        best = max(chanced, key=_stated)
        return CardChance(chance=best.chance, kind=best.kind.value, source=best.reference)
    return CardChance(kind=ways[0].kind.value, source=ways[0].reference)


def _stated(one: ItemSource) -> float:
    """The chance a source states; 0 where it states none."""
    return 0.0 if one.chance is None else float(one.chance)
