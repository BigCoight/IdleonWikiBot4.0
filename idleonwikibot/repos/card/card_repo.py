"""Monster cards, keyed by the id their artwork is named after."""

from __future__ import annotations

from idleonwikibot.models.card.card import Card
from idleonwikibot.models.item.specific.tables import name_conflicts
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.names import NameSource, ShippedNames
from idleonwikibot.repos.overrides import card_sets, is_placeholder

#: What a card is called when its id is in no card set. 3.0's name for the same
#: case, kept so the placeholder rules recognise it.
UNNAMED_CARD = "FILLER"

#: The `Type` values `MonsterDefinitions` gives the things that are registered
#: as monsters but are really resource nodes -- an ore vein, a tree, a fish, a
#: bug. **A card of one of these is named after what it yields**, not after the
#: node: the copper vein is called `Copper` and its card is the `Copper Ore`
#: card. Every other card is named after the monster.
#:
#: This is the game saying so, in a field it ships: 76 of 410 registrations are
#: one of these four and the other 334 are `Monster`. It replaces a
#: hand-written table of three crystal ids, which had gone stale -- `Crystal4`,
#: `Crystal5` and `Crystal6` arrived later and were published as `Magma Geode`,
#: `Spirit Diamond` and `Gem to W7`, gemstones that merely share an id with
#: them. That is decision 117's collision, live in the export.
RESOURCE_TYPES = frozenset({"Ore", "Tree", "Fish", "Bug"})


class CardRepo(Repository[Card]):
    """Every card, from all thirteen sets.

    ``CardStuff`` is a list of sets, each a list of cards. The set a card is in is
    already carried by the first letter of its id -- ``A0`` is the first card of
    set A -- so the sets are flattened and the id kept as the key.

    **This is where a card's name is worked out** (decision 130). It used to sit
    in `SpecificItemRepo`, which is one of three places that want it: the item
    export, the card export, and `AssetRepo`'s family route, which reaches a card
    through `2CardsA7.png`. A rule with this many exceptions -- crystals, ore
    collisions, the two Ghosts -- computed in one place and read in the other two
    is the only arrangement where they cannot disagree.
    """

    sections = ("CardStuff",)
    category = "Cards"

    #: For the one field that decides which namespace a card's name comes from.
    #: The names themselves come through `ShippedNames`, so a version with no
    #: item table still yields cards -- unnamed, which is true.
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
                card.display_name = self._card_name(card)
                card.category = category
                card.order = index + 1
                self.add(card.id, card)

    def _card_name(self, card: Card) -> str:
        """What a card is called: the thing it is a card of, plus " Card".

        The card's own display name is a placeholder in the item table, so the
        name comes from whatever the card depicts -- and **which namespace that
        is comes from the game, not from trying one and then the other**. 58 of
        273 card subjects exist in both namespaces (decision 117's collision),
        and asking the item table first got 52 of them right and six wrong. The
        registration's own `Type` says which is which.

        Reached through :class:`ShippedNames` rather than through declared
        dependencies, so a version that ships no item table still yields cards.
        The names are then missing, which is true, rather than the build failing.
        """
        monster = self.monsters.get(card.monster)
        kind = monster.type if monster is not None else ""
        source = (
            NameSource.ITEM if kind in RESOURCE_TYPES else NameSource.MONSTER
        )
        subject = ShippedNames.for_version(self.version).get(source, card.monster)
        # Two monsters are called "Ghost" and the wiki can only have one page
        # under that name, so the card takes the disambiguated form.
        subject = name_conflicts().get(subject or "", subject or "")
        return f"{subject} Card" if subject else UNNAMED_CARD
