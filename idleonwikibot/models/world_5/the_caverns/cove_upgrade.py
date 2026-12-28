"""One upgrade of the Cove."""

from __future__ import annotations

from typing import ClassVar

from pydantic import Field

from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import KeyedByIndex, WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, ItemId, Numeric
from idleonwikibot.overrides.constants import section_column

#: Upgrades on each page of the Cove screen (``_GenINFO[270]`` picks the page).
PER_PAGE = section_column(12)


class CoveUpgrade(BonusCurved, WordsInDescription, KeyedByIndex):
    """One upgrade of the Cove, from four `RandoListo2` entries by position.

    Entries 11 to 14 are 24 wide and line up: name, description, the bonus a
    level adds (``Cglunko_upgBon``: the level times it) and the base of the
    cost curve (``Cglunko_upgCost``: it raised to the level, plus the level).
    The Cove screen shows twelve to a page, so upgrade *i* is on page
    ``i // 12``. ``{`` in the description is where the game writes the bonus.

    The game names an upgrade it has not made ``IDK_Broh``; that row is the
    game's and is kept.
    """

    #: The position in the four lists, from 0.
    index: Count
    name: DisplayText
    description: DisplayText
    #: `RandoListo2[13]`: what one level adds.
    bonus_per_level: Numeric
    #: `RandoListo2[14]`: the base the cost raises to the level.
    cost_base: Numeric
    #: The shape item's id with its slot left as ``{}``: given by the repository, which holds it until a fact reads
    #: the screen's counter; not a value of the upgrade's own.
    shape_item: str = Field(exclude=True)

    @property
    def page(self) -> int:
        """The Cove screen's page the upgrade is drawn on, from 0."""
        return self.index // PER_PAGE

    @property
    def shape(self) -> ItemId:
        """The shape item the upgrade is paid in: two upgrades to a shape, a page's shapes after the last page's."""
        return ItemId(self.shape_item.format(self.index % PER_PAGE // 2 + PER_PAGE // 2 * self.page))

    def derived(self) -> dict[str, object]:
        """The page and the shape, worked out from the upgrade's place."""
        return {"page": self.page, "shape": self.shape}

    class Meta:
        match_on = "index"
        hide = ("index",)
        #: ``Cglunko_upgCost`` with no discount: five times as much on every second upgrade.
        costs = (
            Cost(formula="floor(ifequal({index} % 2, 1, 5, 1) * (pow({cost_base}, L) + L))"),
        )

    def render(self) -> str:
        return str(self.name)

    #: The ``$`` of the upgrade's text: the bonus as a discount, ``100 × (1 − 1 ÷
    #: (1 + bonus / 100))``, as the game divides a cost by ``1 + bonus / 100``
    #: (``Cglunko_upgCost``).
    dollar_curve: LevelCurve | None = None

    #: The bonus is the level times this (``Holes2("Cglunko_upgBon")``).
    level_times: ClassVar[str] = "bonus_per_level"

    def other_curves(self) -> dict[str, LevelCurve | None]:
        """The text's ``$``: the bonus as a discount."""
        per = float(self.bonus_per_level or 0)
        return {"dollar_curve": LevelCurve(kind="cheaper", per=per) if per else None}


