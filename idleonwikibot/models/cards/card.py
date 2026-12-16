"""Monster cards."""

from __future__ import annotations

from enum import StrEnum
from typing import ClassVar

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.term_row import TermKey, TermRead
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class CardReading(StrEnum):
    """How a stat formula's term finds a card: by the bonus its effect keys, or by its monster (its level)."""

    BONUS = "bonus"
    LEVEL = "level"


class Card(BonusCurved):
    """One card.

    Source row, five columns::

        mushG  A0  5  +{_Base_HP  12

    The first two are settled by the game's own code: column 0 is the monster the
    card comes from, and column 1 is the card's id, which is what its artwork is
    named after -- ``addImgInst("2Cards" + CardStuff[g][c][1] + ".png")``.

    Columns 2 and 4 were ``x1`` and ``x2`` because nothing in the bundle reads
    them by a name. **The wiki does**: `Template:InfoCard` takes exactly two
    numbers per card, `reqtier` and `bonus`, and derives everything else from
    them -- and `Green Mushroom Card` publishes `bonus=12`, `reqtier=5.0`
    against this row's `12` and `5`. So they are named after what the wiki calls
    them rather than after a guess.
    """

    monster: str = column(0)
    id: str = column(1)
    #: How many copies the first star tier asks for. The wiki's `reqtier`, which
    #: `Template:InfoCard/TierReqForm` turns into the whole ladder.
    tier_requirement: Numeric = column(2)
    effect: DisplayText = column(3)
    #: What one star tier gives. **The seven tiers are this number times one to
    #: seven** -- the wiki's own template hardcodes `bonus*2` through `bonus*7`
    #: beside the bare value -- so a card's whole bonus table is this one
    #: number, and a patch note that printed all seven would report one change
    #: seven times.
    bonus: Numeric = column(4)

    #: What the card is called: the thing it is a card *of*, plus " Card" --
    #: `Green Mushroom Card`. Worked out by `CardRepo`, which is the one place
    #: that knows the exceptions; the monster's own name is not
    #: stored, because `monster` keys `MonsterRepo` directly.
    display_name: str = ""

    #: Which of the thirteen sets this card belongs to. Nothing in the row says
    #: so -- only the position of the list the row came out of, which is why the
    #: set names are hand-maintained in `overrides/tables/item_tables.toml`.
    category: str = ""

    #: Position within the set, from 1. The wiki lays each set out in this order
    #: and the game's own card pages are numbered by it.
    order: Count = 0

    class Meta:
        width = 5
        match_on = "id"
        #: The set the card belongs to. **The game does not write it on the
        #: card** -- only the card's position in `CardStuff`'s outer array says
        #: which set it is in, and the thirteen names are a person's, written in
        #: `overrides/tables/item_tables.toml`. A page listing `Verminous Card`
        #: and `Green Mushroom Card` under one heading saying `Card` has grouped
        #: nothing; under `Bosses` and `Blunder Hills` it reads as the card
        #: album does.
        kind = "category"
        #: The monster the card is of. The card's own name **is** that monster's
        #: name with " Card" after it -- `fm_rat` is `Verminous` is
        #: `Verminous Card` -- so the heading has already said it, in a word a
        #: reader knows rather than the id.
        hide = ("monster", "id", "order")

    def render(self) -> str:
        return self.display_name or self.id

    #: The bonus is the tier times this.
    level_times: ClassVar[str] = "bonus"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A card grows with its tier."""
        return BonusFace(name=str(self.display_name), text=text, curve=counted(self.bonus_curve, "tier"))

    def term_read(self, reading: str) -> TermRead | None:
        """The card by its effect (the card bonus the effect's text keys) or by its monster (its level)."""
        match CardReading(reading):
            case CardReading.BONUS:
                keys: list[tuple[TermKey, int | None]] = [(str(self.effect), None)]
            case CardReading.LEVEL:
                keys = [(str(self.monster), None)]
        return TermRead(keys=keys, words=[str(self.effect)])
