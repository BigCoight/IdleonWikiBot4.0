"""Construction buildings."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ConstructionBuilding(Model, WordsInBonus):
    """One tower or building.

    Its description and bonus text arrive as a single column split on the marker
    ``@ Current Bonuses: @``, and its two level-up costs are spread across four
    columns: names at 4 and 5, quantities at 6 and 7.
    """

    name: DisplayText = column(0)
    description: DisplayText
    bonus: DisplayText
    level_up_req: list[Component] = []
    max_level: Count = column(8)
    cost_increment: Numeric = column(9)
    bonus_increment: list[Numeric] = []
    misc: Count = column(10)
    #: The build requirement's base: `TowerBuildReq` is this times
    #: `cost_increment` to the building's level (`RANDOlist[13]`).
    build_requirement_base: Numeric | None = None
    #: What the building says before it is built (`RANDOlist[14]`).
    unbuilt_description: DisplayText | None = None

    class Meta:
        match_on = "name"
        costs = (Cost(
            formula="ifequal({place}, 0, 2 * pow(L + 1, 2) * pow(1.3, L + 1), "
                    "{build_requirement_base} * pow({cost_increment}, L))",
            levels="max_level", label="Build required per level",
        ),)

    def render(self) -> str:
        return self.name

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A building's bonus a level."""
        per = LevelCurve.per_level(self.bonus_increment[0]) if self.bonus_increment else None
        return BonusFace(name=str(self.name), text=text, curve=counted(per))
