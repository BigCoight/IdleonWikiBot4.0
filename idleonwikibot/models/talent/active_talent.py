"""One attack move."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class ActiveTalent(Model):
    """An attack move: its multipliers, its cost, and how it behaves while AFK.

    The game's own field names are kept for the four whose meaning nobody has
    worked out -- `K`, `D`, `s` and `inputReq`. 3.0 kept them too. They are
    single letters rather than positions, so the unnamed-column sweep cannot
    address them: the section is a mapping, not rows.
    """

    name: DisplayText

    #: The game's own names, meaning unknown.
    K: Numeric = 0
    D: Numeric = 0
    s: Numeric = 0
    input_req: Count = 0

    cooldown: Numeric = 0
    cast_time: Numeric = 0
    mana_cost: Count = 0

    #: How the move behaves when the character is left running it.
    afk_range: Count = 0
    afk_type: str = ""
    afk_activity: Count = 0

    class Meta:
        match_on = "name"

    def render(self) -> str:
        return str(self.name)
