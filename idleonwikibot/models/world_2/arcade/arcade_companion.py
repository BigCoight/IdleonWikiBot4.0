"""A companion the arcade bonus rule reads, by the page input it sets."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ArcadeCompanion(Model):
    """A companion ``ArcadeBonus`` reads: the page input that sets it, its row in ``CompanionDB``, the shop's top
    level the rule is run at, and the value the game's ``Companions`` returns for it owned (``bonus``) and upgraded
    (``upgraded``): the page input's value each way."""

    input: str
    order: Count
    #: Its key in `CompanionRepo`.
    key: str
    level: Count
    bonus: Numeric
    upgraded: Numeric | None = None

    class Meta:
        hide = ("order", "key", "level")

    def render(self) -> str:
        return f"{self.input}: companion {self.order} ({self.bonus}, upgraded {self.upgraded})"
