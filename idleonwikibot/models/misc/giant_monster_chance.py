"""The chance of the next giant monster."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class GiantMonsterChance(Model):
    """The chance a kill spawns a giant monster, after ``spawned`` giants have spawned."""

    #: ``OptionsListAccount[57]``, the giants spawned so far.
    spawned: Count
    #: ``ArbitraryCode("GiantMob")`` with Tachion of the Titans at its first
    #: level and nothing else that changes it.
    chance: Numeric

    class Meta:
        match_on = "spawned"

    def render(self) -> str:
        return f"{self.spawned}: {self.chance:g}"
