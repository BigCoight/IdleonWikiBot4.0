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

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
