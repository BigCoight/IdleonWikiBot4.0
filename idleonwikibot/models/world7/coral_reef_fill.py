"""What the Coral Reef screen puts in one mark of one coral's description."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count, Numeric


class CoralReefFill(Model):
    """One mark of one coral's text, and what the screen fills it with.

    **Per level only where the fill is the coral's level times a constant.**
    Paragorgia's ``{`` is ``3 * level``: 3 per level. A fill of any other shape
    (``ceil(level / 4)``, Brain Coral's Grind Time total, which reads other
    systems) has no amount per level, and a page draws its mark as the game's
    figure it cannot know.
    """

    #: The coral's position in ``CoralReef`` (`CoralReefUpgradeRepo`'s key).
    coral: Count
    #: ``{``, ``}`` or another of the game's marks.
    mark: str
    #: The screen's expression, as the bundle writes it.
    expression: str
    per_level: Numeric | None = None
    #: The fill as a curve of the coral's level, with what other systems add
    #: (Brain Coral's Clamworks, Minehead and Meritocracy shares) held at none.
    curve: LevelCurve | None = None

    class Meta:
        match_on = "coral"

    def render(self) -> str:
        return f"{self.coral} {self.mark}: {self.per_level if self.per_level is not None else self.expression}"
