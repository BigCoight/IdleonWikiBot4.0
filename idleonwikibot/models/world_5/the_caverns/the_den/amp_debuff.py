"""What a Dawg Den amplifier does to the hounds, by its level."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class AmpDebuff(Model):
    """Amplifier ``amplifier``'s effect: ``formula`` on ``L``, its level.

    The formula is plain arithmetic with ``pow(a, b)``
    (`facts.world_5.the_caverns.the_den.amp_debuffs`); it fills the ``{`` of the amplifier's text.
    """

    amplifier: Count
    formula: str

    class Meta:
        match_on = "amplifier"

    def render(self) -> str:
        return f"amplifier {self.amplifier}: {self.formula}"
