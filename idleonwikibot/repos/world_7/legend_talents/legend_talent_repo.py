"""LegendTalent."""

from __future__ import annotations

from idleonwikibot.facts.world_7.legend_talents.legend_talent_names import (
    LEGEND_TALENT_NAMES,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_7.legend_talents.legend_talent import LegendTalent
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_7.legend_talents.legend_talent_fill_repo import (
    LegendTalentFillRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_bonus_repo import (
    ResearchGridBonusRepo,
)
from idleonwikibot.repos.world_7.research.research_grid_fills_facts import (
    ResearchGridFillsFacts,
)

#: The `Spelunky` entry listing the talents in the screen's order, by index.
ORDER = section_index("Spelunky", "LegendTalentOrder")


class LegendTalentRepo(Repository[LegendTalent]):
    """`LegendTalents`, keyed by name, each with its place on the screen (`Spelunky[26]`).

    The talents a Menagerie unlock adds are `filler` in the data and named by the Legend Talents
    screen when it opens (``legend_talent_names``); they take that name, and the unlock.
    """

    talent_rows = Section(Texts, "LegendTalents")
    order_values = Section(Texts, "Spelunky", entry=ORDER, one=True, optional=True)
    #: The talents are `LegendTalents` rows; `Spelunky` gives only their positions.
    columns_from = "LegendTalents"
    place = Place("Legend Talents")

    fills: LegendTalentFillRepo
    #: Research came after Legend Talents: a build without it still has the talents.
    grid_fills: ResearchGridFillsFacts | None
    grid_squares: ResearchGridBonusRepo | None

    def build(self) -> None:
        held = self.order_values
        order = held.values if held is not None else []
        added = self.fact(LEGEND_TALENT_NAMES)
        named = added.names if added else {}
        for index, entry in self.talent_rows.items():
            raw = entry.values
            if str(index) in named and raw[0] == "filler":
                raw = [named[str(index)], *raw[1:]]
            try:
                row = LegendTalent.from_row(
                    raw, position=order.index(str(index)) if str(index) in order else None
                )
                if added is not None and str(index) in named:
                    row.menagerie_unlock = added.unlock
            except ValueError as error:
                self.version.problem(f"LegendTalents row {index}: {error}")
                continue
            self.add(str(row.name), row)
        self._fills()

    def raised_levels(self, key: str) -> int:
        """The most levels the talent called ``key`` gains over its own max: its Research Grid squares' and the Menagerie's."""
        at = next((index for index, one in enumerate(self.as_list) if str(one.name) == key), None)
        grid = self.grid_fills.row() if self.grid_fills is not None else None
        if at is None or grid is None or self.grid_squares is None:
            return 0
        squares = {int(one.square): one for one in self.grid_squares.as_list}
        from_grid = sum(int(float(squares[int(square)].max_level)) for square, listed in grid.legend_talents.items()
                        if int(square) in squares and at in (int(one) for one in listed))
        given = grid.menagerie_legend_talents
        from_menagerie = given.levels if given is not None and at in (int(one) for one in given.talents) else 0
        return from_grid + from_menagerie

    def _fills(self) -> None:
        """Each row's curves from the Legend Talents screen's fills, joined by its place among the keyed rows."""
        held = {int(one.index): one for one in self.fills.as_list}
        for at, one in enumerate(self.by_key.values()):
            found = held.get(at)
            if found is None:
                continue
            one.dollar_curve = found.curve
