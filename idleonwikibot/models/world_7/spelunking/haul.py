"""One thing a spelunking object can drop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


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

    :attr:`uses_per_run` is read by the rack the player fills before a run,
    indexed by the item chosen for a slot, exactly as the colour is.
    """

    #: Which drop this is, from 1. The identity, since the game gives the slot
    #: a number and the name is what it means.
    position: Count
    name: DisplayText
    #: The three numbers the game draws this drop's text in, comma-separated.
    colour: DisplayText
    #: How many times this can be used in one run: a rack slot holding it
    #: starts with this many and spends one per use.
    uses_per_run: Numeric = at(0)

    class Meta:
        match_on = "name"
        hide = ("position",)

    def render(self) -> str:
        return str(self.name)
