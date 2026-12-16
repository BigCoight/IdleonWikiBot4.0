"""One line of the character slots' levels: the family level each slot opens at, or the average
character level that is."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class SlotLine(StrEnum):
    """Which level a line gives per slot."""

    #: The total family level the slot opens at (`CharacterSlot.family_level_required`).
    TOTAL = "total"
    #: That level shared over the characters already made, rounded up: what each needs on average.
    AVERAGE = "average"


class SlotLevel(Model):
    """One slot's level on a line; None where the game never opens the slot, or no character came before."""

    value: Count | None


class CharacterSlotLine(Model):
    """A line of levels, one per slot from the first."""

    key: SlotLine
    levels: list[SlotLevel]

    class Meta:
        show = ("key",)
        match_on = "key"

    def render(self) -> str:
        return f"{self.key}: {len(self.levels)} slots"
