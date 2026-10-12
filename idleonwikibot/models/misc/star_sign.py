"""One star sign."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class StarSign(Model):
    """A sign, its bonuses, and where it sits in the constellation interface.

    Two sections describe one sign. `StarSigns` holds the name and up to three
    bonus lines; `SSignInfoUI` holds the interface position, and is joined by the
    index in its first column rather than by row order -- the game writes that
    index out, so using it is free and using position instead would be an
    assumption.

    **The bonus lines are kept as a list.** Joined into one string with spaces
    they read as one sentence and cannot be split again.
    """

    index: Count
    name: DisplayText
    #: One entry per bonus the sign gives. The game's blank `_` is left out.
    bonuses: list[DisplayText] = []
    #: The key each bonus is totalled under, in the bonuses' order
    #: (`MiningEff`, `MultiOre`): what the game's formulas read the sign by,
    #: `DNSM.StarSigns["MiningEff"]`. Written in code, not in `StarSigns`
    #: (the `star_sign_keys` fact). Empty for a sign the code keys by number.
    keys: list[str] = []
    #: Whether a new player starts with the sign unlocked (the
    #: ``starting_star_signs`` fact).
    starts_unlocked: bool = False

    x: Count = 0
    y: Count = 0
    #: The sign's row in `SSignInfoUI`, which is where the chart draws it: rows
    #: 0-33 are the first chart, 34-63 the second, 64-93 the third, and the
    #: interface draws the sign in row 21, 9 or 15 of its chart with the larger
    #: cosmos icon. Not the sign's index: row 8 holds sign 21. `None` for a sign
    #: with no interface row.
    interface_row: Count | None = None
    #: How many signs must be unlocked first.
    previous_required: Count = 0
    cost: Count = 0

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {', '.join(str(b) for b in self.bonuses)}"
