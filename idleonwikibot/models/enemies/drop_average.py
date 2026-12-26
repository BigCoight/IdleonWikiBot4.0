"""The average drops of one kill as one formula of the drop rate."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class DropAverage(Model):
    """What :class:`~idleonwikibot.models.enemies.drop_count.DropCount` lists at some drop rates, at any: a
    formula of the drop's chance (``chance``) and the drop rate (``dropRate``), and the two chances the
    table holds. The chance times the rate is rounded above ``rounded_above``, and at most 1 up to there."""

    formula: str
    rounded_above: Numeric
    half: Numeric
    whole: Numeric

    def render(self) -> str:
        return self.formula
