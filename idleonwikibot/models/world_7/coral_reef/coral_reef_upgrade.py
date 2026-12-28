"""CoralReefUpgrade."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.types import DisplayText, Numeric


class CoralReefUpgrade(Model):
    """One upgrade of the coral reef, and where its parts are drawn.

    Twelve of the fourteen columns are the developer's own notes: two are the
    cost curve and the rest are screen positions, which is why nothing in the
    game's logic ever named them.

    **Column 13 is not carried.** The notes call it `maxed out description` and
    nothing here reads it.
    """

    desc: DisplayText = column(0)
    #: The developer's notes: `Max LV`.
    max_level: Numeric = column(1)
    #: The developer's notes: `Cost base`.
    cost_base: Numeric = column(2)
    #: The developer's notes: `Cost^LV`.
    cost_scaling: Numeric = column(3)
    #: The developer's notes: `DescWidth`.
    description_width: Numeric = column(4)
    #: The developer's notes: `Xbg`.
    background_x: Numeric = column(5)
    #: The developer's notes: `Ybg`.
    background_y: Numeric = column(6)
    #: The developer's notes: `XcoralLv`.
    level_x: Numeric = column(7)
    #: The developer's notes: `YcoralLv`.
    level_y: Numeric = column(8)
    #: The developer's notes: `XoffsetcoralLV`.
    level_offset_x: Numeric = column(9)
    #: The developer's notes: `YoffsetcoralLV`.
    level_offset_y: Numeric = column(10)
    #: The developer's notes: `Xdesc(mid)`.
    description_x: Numeric = column(11)
    #: The developer's notes: `Ydesc`.
    description_y: Numeric = column(12)
    #: Each mark of the text (``{``, ``}``) as a curve of the coral's level, as
    #: the screen fills it (`CoralReefFillFacts`); set by the repository, empty
    #: for a mark whose fill reads more than the level.
    mark_curves: dict[str, LevelCurve] = {}

    class Meta:
        width = 14
        #: ``ReefCost``.
        costs = (
            Cost(formula="{cost_base} * pow({cost_scaling}, L)", levels="max_level"),
        )

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A coral's text, each mark filled from the curve its screen fills it with."""
        return BonusFace(text=text, marks=dict(self.mark_curves))
