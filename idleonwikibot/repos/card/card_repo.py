"""Monster cards, keyed by the id their artwork is named after."""

from __future__ import annotations

from idleonwikibot.models.card.card import Card
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.overrides import card_sets, is_placeholder


class CardRepo(Repository[Card]):
    """Every card, from all thirteen sets.

    ``CardStuff`` is a list of sets, each a list of cards. The set a card is in is
    already carried by the first letter of its id -- ``A0`` is the first card of
    set A -- so the sets are flattened and the id kept as the key.
    """

    sections = ("CardStuff",)
    category = "Cards"

    monsters: MonsterRepo

    def is_placeholder(self, key: str, value: Card) -> bool:
        """Padding here is recognisable from the monster, not the id.

        Every set is padded out to a fixed length with rows reading
        ``Blank A0 10 +{% 3``. They all carry the id ``A0``, which is a real
        card's id -- so keying on it would collide with the Green Mushroom card
        and drop it from the keyed export.
        """
        return is_placeholder(value.monster) or is_placeholder(key)

    def build(self) -> None:
        sets = card_sets()
        groups = self.section()
        if len(groups) != len(sets):
            self.version.problem(
                f"CardStuff holds {len(groups)} set(s) but "
                f"overrides/item_tables.toml names {len(sets)}"
            )
        for group, cards in enumerate(groups):
            # A set with no name still yields its cards -- the rows are real and
            # the ids are unaffected. Only the label is missing, and inventing
            # one would be worse than leaving it blank.
            category = sets[group] if group < len(sets) else ""
            for index, row in enumerate(cards):
                try:
                    card = Card.from_row(row)
                except (ValueError, IndexError) as error:
                    self.version.problem(f"CardStuff[{group}][{index}]: {error}")
                    continue
                monster = self.monsters.get(card.monster)
                if monster is not None:
                    card.display_name = monster.name
                card.category = category
                card.order = index + 1
                self.add(card.id, card)
