"""A talent whose highest level other talents raise."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class TalentCapBooster(Model):
    """Talent ``talent``'s highest level: ``base`` plus what each booster talent gives."""

    talent: Count
    base: Count
    #: The talents adding to the cap, by id, in the code's order.
    boosters: list[Count]

    def render(self) -> str:
        return f"talent {self.talent}: {self.base} + talents {self.boosters}"
