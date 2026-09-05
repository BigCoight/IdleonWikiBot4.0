"""One alchemy bubble."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.common.component import Component
from idleonwikibot.models.types import Count, DisplayText, Numeric


class Bubble(Model):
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

    name: DisplayText = at(0)
    x1: Numeric = at(1)
    x2: Numeric = at(2)
    #: `addDECAY`, `decayMulti` and friends -- the game's word for the curve.
    scaling: DisplayText = at(3)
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

    class Meta:
        match_on = "name"
        #: Which cauldron brews it. A page listing every bubble under one
        #: heading saying `Bubble` has grouped nothing; under `Power Cauldron`
        #: and `Quicc Cauldron` it reads as the alchemy screen does -- and the
        #: field stops being written on every row, because the heading has said
        #: it.
        kind = "cauldron"

    def render(self) -> str:
        return str(self.name)
