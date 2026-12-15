"""Monster cards, keyed by the id their artwork is named after."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.cards.card import Card
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import card_sets, is_placeholder
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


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

    card_groups = Section(Texts, "CardStuff", grouped=True)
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

    #: Each group's set name, in ``CardStuff``'s order (None for a group the names do not hold), once built.
    group_names: list[str | None]

    def build(self) -> None:
        self.group_names = self._set_names()
        for (group, cards), category in zip(self._groups(), self.group_names, strict=True):
            for index, row in cards.items():
                try:
                    card = Card.from_row(row.values)
                except (ValueError, IndexError) as error:
                    self.version.problem(f"CardStuff[{group}][{index}]: {error}")
                    continue
                if category is not None:
                    card.category = category
                card.order = index + 1
                self.add(card.id, card)

    def _set_names(self) -> list[str | None]:
        """Each group's set name, in ``CardStuff``'s order, by the monster of its first card (``card_sets``).

        A group whose first card the names do not hold is recorded as a problem and left unnamed: its rows are
        real and the ids unaffected, and a name taken from its position would rename it whenever a build adds
        or lacks a set before it.
        """
        sets = card_sets()
        names: list[str | None] = []
        for group, cards in self._groups():
            first = next(iter(cards.values()), None)
            monster = str(first.values[0]) if first is not None and first.values else None
            name = sets.get(monster) if monster is not None else None
            if name is None:
                self.version.problem(
                    f"CardStuff[{group}] starts with {monster!r}, which overrides/tables/item_tables.toml card_sets "
                    f"does not name"
                )
            names.append(name)
        return names

    def _groups(self) -> list[tuple[int, dict[int, Texts]]]:
        return [(held.position, held.rows) for held in self.card_groups]
