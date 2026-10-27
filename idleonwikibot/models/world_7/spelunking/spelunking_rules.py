"""Spelunking's loose constants: character slots and run bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class SpelunkingRules(Model):
    """Spelunking's loose constants: character slots and run bonuses.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: `Spelunk("PlayerSelectSlots", t)`: the characters a run can take, by `t`.
    character_slots: list[int]
    #: A run's bonuses as the screen lists them; `NA` is a slot the screen skips.
    run_bonus_texts: list[DisplayText]

    def render(self) -> str:
        return "SpelunkingRules"
