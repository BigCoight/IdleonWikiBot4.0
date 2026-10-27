"""How many atoms the Atom Collider offers and how high each levels."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class AtomRuleSource(Model):
    """One bonus a rule reads: ``<block>("<bonus>", <number>)``, times ``times``."""

    block: str
    bonus: str
    number: Count
    times: Count = 1

    class Meta:
        #: The code call a source reads (its block, bonus key, index and
        #: multiplier) is the game's code, not a value a player reads.
        hide = ("block", "bonus", "number", "times")


class AtomRules(Model):
    """The first ``available`` atoms are open; each of ``opens`` opens the next.

    Every atom's level cap is ``max_base`` plus each of ``max_sources``' values
    times its multiplier.
    """

    available: Count
    opens: list[AtomRuleSource]
    max_base: Count
    max_sources: list[AtomRuleSource]

    def render(self) -> str:
        return f"{self.available} atoms open, {len(self.opens)} more to open"

    class Meta:
        hide = ("max_sources",)
