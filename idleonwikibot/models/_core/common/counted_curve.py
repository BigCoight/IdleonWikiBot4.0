"""A per-level curve that grows with something other than the level, or from a level offset."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve

#: How a bonus grows with its level, by the kind of the game's scaling its curve is read
#: from (``LevelCurve.kind``); a constant has none.
GROWTH = {
    "add": "Linear", "intervalAdd": "Stepped", "ceil": "Stepped",
    "decay": "Diminishing", "decayMulti": "Diminishing", "cheaper": "Diminishing", "charm": "Diminishing",
    "addDecay": "Diminishing", "addRising": "Accelerating", "double": "Accelerating", "power": "Accelerating",
}


class CountedCurve(Model):
    """A curve with what it grows with (``tier``, ``rarity``; ``level`` by default) and an
    offset added to that counter first. The writer publishes it as the curve itself, the two
    fields inside it."""

    curve: LevelCurve
    counter: str = "level"
    offset: int = 0

    class Meta:
        whole = True

    @property
    def growth(self) -> str:
        """How the bonus grows (:data:`GROWTH`); "" for a kind with none."""
        return GROWTH.get(self.curve.kind, "")
