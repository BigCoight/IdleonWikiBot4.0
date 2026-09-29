"""One thing a spelunking object can drop."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.base import column as at
from idleonwikibot.models.types import Count, DisplayText, Numeric


class SpelunkingHaul(Model):
    """A drop type, its colour, and the number the game keeps beside it.

    Three entries of the ragged ``Spelunky`` array describe the twelve between
    them -- the names, the numbers and the colours -- and none is a row of its
    own, so the position pairs them and the repository fills :attr:`position`
    in. The game indexes all three by the same value, the slot a player has
    chosen, which is what says they belong together.

    ``colour`` is the game's own, written ``255,206,70`` and split on the comma
    where the game draws with it. Kept as the game writes it rather than turned
    into a hex code: nothing here knows what a page wants, and the three numbers
    are what the bundle holds.

    ``x1`` keeps a neutral name. It is 1 on seven of the twelve and 2, 3, 4 or
    10 on the rest, which is the shape of a weight or a tier, and **nothing
    states which** -- no rule reads it under a name and the wiki has never
    published it. A guessed label here would be read as a fact.
    """

    #: Which drop this is, from 1. The identity, since the game gives the slot
    #: a number and the name is what it means.
    position: Count
    name: DisplayText
    #: The three numbers the game draws this drop's text in, comma-separated.
    colour: DisplayText
    #: Position 0 of its own entry, which is a plain list of one value per
    #: drop rather than a row. `SpelunkingHaulRepo.row_path` names the entry.
    x1: Numeric = at(0)

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
