"""One alchemy bubble."""

from __future__ import annotations

from enum import StrEnum
from typing import ClassVar

from idleonwikibot.models._core.columns import column, held
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.term_row import TermRead
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class BubbleReading(StrEnum):
    """How a stat formula's term reads the alchemy rows: a cauldron's bubbles, or the vials."""

    BUBBLES = "bubbles"
    VIALS = "vials"


#: The cauldron the game files its vials under.
VIALS = "Vials"


class AlchemyBubble(BonusCurved):
    """A bubble: what it gives, how it scales, and what it is brewed from.

    Rows are 12, 16 or 17 columns wide across the six cauldrons, so the
    ingredients are read by walking the pairs the row actually has rather than
    from fixed positions. Refusing any row shorter than nine, or stopping at the
    first ingredient reading `Blank`, reads the narrow cauldrons wrong.
    """

    #: Which cauldron brews it, and its place within that cauldron. Neither is
    #: on the row: the section groups bubbles by cauldron and position is the
    #: only thing that says which.
    cauldron: str
    index: Count

    name: DisplayText = column(0)
    #: How the bonus grows with the bubble's level: the game's own function and
    #: the two arguments it takes.
    #:
    #: **The three were `x1`, `x2` and `scaling` and are one thing.** The
    #: coefficients mean different things under different curves -- `x1=2,
    #: x2=50, decayMulti` is *a multiplier approaching 3x, half of it at level
    #: 50* while `x1=23.5, x2=1.5, bigBase` is *23.5 base, plus 1.5 per level*
    #: -- so naming them apart from the function would invent a meaning the game
    #: does not give them. The wiki's own `{{Bubble}}` keeps them together and
    #: unnamed for the same reason, and `models.formula` already reads 208 of
    #: the 232 curves into English.
    #:
    scaling: Scaling | None = held(func=3, x1=1, x2=2)
    description: DisplayText = at(9)
    #: What the bonus is called where the game names it. The last column, whose
    #: position moves with the row's width.
    bonus_key: str = ""

    requirements: list[Component] = []

    #: Per cent chance the brew works, on the vials only. `None` everywhere else
    #: and that is the honest answer rather than a gap: a cauldron bubble is
    #: bought, not rolled, so there is no chance to state. The game keeps this in
    #: a table of its own, in step with the vial rows of this one.
    chance: Numeric | None = None

    #: What each purchase multiplies the price by, on the Liquid Shop rows only:
    #: the game's ``CauldronCosts`` rule charges the base quantity times this
    #: raised to the purchases made so far. Column 4 of those rows. `None` on
    #: the cauldrons and vials, whose column 4 that rule does not read.
    cost_growth: Numeric | None = None

    class Meta:
        match_on = "name"
        #: Which cauldron brews it. A page listing every bubble under one
        #: heading saying `AlchemyBubble` has grouped nothing; under `Power Cauldron`
        #: and `Quicc Cauldron` it reads as the alchemy screen does -- and the
        #: field stops being written on every row, because the heading has said
        #: it.
        kind = "cauldron"
        #: The game names the bubble and the repository keys it by cauldron and
        #: name together, so a heading falling back to the key read
        #: `Power Cauldron: ROYAL RICHES` under a section already headed
        #: `Power Cauldron`.
        title = "name"
        hide = ("bonus_key", "index")

    def row_label(self) -> str:
        """The cauldron that brews it: two bubbles of one name are told apart by it."""
        return self.cauldron

    def render(self) -> str:
        return str(self.name)

    #: The bubble's scaling.
    scaled_by: ClassVar[str] = "scaling"

    def term_read(self, reading: str) -> TermRead | None:
        """The row by its bonus key, as a bubble or as a vial: the other's rows do not count."""
        if (BubbleReading(reading) is BubbleReading.VIALS) != (self.cauldron == VIALS):
            return None
        return TermRead(keys=[(self.bonus_key, None)], words=[str(self.description)])
