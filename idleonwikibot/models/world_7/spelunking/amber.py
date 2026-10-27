"""One rung of the spelunking amber ladder."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class SpelunkingAmber(Model):
    """An amber tier: how much of the base it is worth, and what unlocks it.

    Amber is not a table in the game's data. It is a branch --
    ``AmberDenominator`` returns 1e36, 1e21, 1e9, 1e3 or 1 depending on which
    shop upgrade you own -- so the ladder is carried in
    ``overrides/tables/spelunking_amber.toml`` with that expression quoted, and
    read here.

    **The colours are the game's own words, not a reading of the pictures.**
    Each rung is unlocked by a shop upgrade whose name says which amber it is:
    *Blue Amber Exclusivity Agreement*, *The Green Amber Clause of the
    Contract*, *The Red Amber Fine Print of the Contract*, *The Pink Amber
    Purposefully-Misleading-Part of the Contract*.

    **Tier 0 has no colour here.** No upgrade unlocks it and the game never
    names it; the wiki calls it Orange, which is the wiki's word to keep.
    """

    #: 0 to 4, as ``AmberIndex`` returns them. Also which ``CaveAmber`` sprite
    #: the game draws, of which there are five.
    tier: Count
    #: How many of the base amber one of these is worth. **A whole number, not
    #: a float**: the top rung is 1e36 and a float cannot hold that exactly --
    #: it comes back as 1000000000000000042420637374017961984, which would go
    #: on the page as the game's own figure and is not one.
    denominator: Count
    #: The colour the unlocking upgrade names, or empty on the base tier.
    colour: DisplayText = ""
    #: The shop upgrade that unlocks it, by name. Empty on the base tier.
    unlocked_by: DisplayText = ""

    class Meta:
        match_on = "tier"

    def render(self) -> str:
        return f"{self.colour or 'base'} ({self.denominator:g})"
