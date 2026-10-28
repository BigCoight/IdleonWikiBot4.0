"""The Clamworks' class EXP multiplier."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric


class ClamworksClassExp(Model):
    """The game's rule (``facts.world_7.the_clamworks.clamworks_class_exp``).

    With ``P`` promotions won, class EXP is multiplied by
    ``1 + max(0, per * (P - above)) / 100``.
    """

    per: Numeric
    above: Numeric

    def render(self) -> str:
        return f"+{self.per}% class EXP per promotion past {self.above}"
