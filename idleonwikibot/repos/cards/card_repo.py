"""Monster cards, keyed by the id their artwork is named after."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.cards.card import Card
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import card_sets, is_placeholder
from idleonwikibot.repos._core.places import Place


class CardRepo(Repository[Card]):
    """Every card, from all thirteen sets.

    ``CardStuff`` is a list of sets, each a list of cards. The set a card is in is
    already carried by the first letter of its id -- ``A0`` is the first card of
    set A -- so the sets are flattened and the id kept as the key.

    **A card's name is not worked out here.** It was, and the rule reached only
    the readers that thought to ask this repository: the item export through
    `SpecificItemRepo`, the card export, and `AssetRepo`'s family route, which
    reaches a card through `2CardsA7.png`. Everything else printed `DONTFILL`
    -- 684 rows of it. `DisplayNameRepo` holds the rule now, along with every
    other name, and this repository takes its own from there like any other.

    The rule itself did not change: a card is named after what it depicts, and
    which namespace that subject is in comes from the game's own `Type`.
    """

    card_groups = GroupedSection(Texts, "CardStuff")
    place = Place("Cards")
    #: Keyed by the card's own id. The resolver reads `CardStuff` itself rather
    #: than reading this repository, which is what lets the naming go this way
    #: round: a card of a resource type is named after an *item*, so a resolver
    #: that asked here would be waiting on the repository waiting on it.
    names_from = NameSource.CARD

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
        groups = self.card_groups
        if len(groups) != len(sets):
            self.version.problem(
                f"CardStuff holds {len(groups)} set(s) but "
                f"overrides/tables/item_tables.toml names {len(sets)}"
            )
        for held in groups:
            group, cards = held.position, held.rows
            # A set with no name still yields its cards -- the rows are real and
            # the ids are unaffected. Only the label is missing, and inventing
            # one would be worse than leaving it blank.
            category = sets[group] if group < len(sets) else ""
            for index, row in cards.items():
                try:
                    card = Card.from_row(row.values)
                except (ValueError, IndexError) as error:
                    self.version.problem(f"CardStuff[{group}][{index}]: {error}")
                    continue
                card.category = category
                card.order = index + 1
                self.add(card.id, card)
