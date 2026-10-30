"""One attack move."""

from __future__ import annotations

from pydantic import AliasChoices, Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ActiveTalent(Model):
    """An attack move: its multipliers, its cost, and how it behaves while AFK.

    The game's own field names are kept for the four whose meaning nobody has
    worked out -- `K`, `D`, `s` and `inputReq`. They are single letters rather
    than positions, so the unnamed-column sweep cannot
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
    afk_range: Count = Field(0, validation_alias=AliasChoices("AFKrange", "afk_range"))
    afk_type: str = Field("", validation_alias=AliasChoices("AFKtype", "afk_type"))
    afk_activity: Count = Field(0, validation_alias=AliasChoices("AFKactivity", "afk_activity"))

    class Meta:
        match_on = "name"
        #: The talent that casts the move already says it, one level up, and it
        #: is the same string: measured on 1.20d, all 92 moves are their
        #: talent's name and only the game's capitals differ -- `CASTLE CONVENE`
        #: under a heading reading `Castle Convene`.
        hide = ("name",)

    def render(self) -> str:
        return str(self.name)
