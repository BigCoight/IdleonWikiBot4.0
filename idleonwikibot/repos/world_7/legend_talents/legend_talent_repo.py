"""LegendTalent."""

from __future__ import annotations

from idleonwikibot.facts.world_7.legend_talents.legend_talent_names import (
    LEGEND_TALENT_NAMES,
)
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_7.legend_talents.legend_talent import LegendTalent
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import OptionalValue, Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.legend_talents.legend_talent_fill_repo import (
    LegendTalentFillRepo,
)

#: The `Spelunky` entry listing the talents in the screen's order, by index.
ORDER = section_index("Spelunky", "LegendTalentOrder")


class LegendTalentRepo(Repository[LegendTalent]):
    """`LegendTalents`, keyed by name, each with its place on the screen (`Spelunky[26]`).

    The talents a Menagerie unlock adds are `filler` in the data and named by the Legend Talents
    screen when it opens (``legend_talent_names``); they take that name, and the unlock.
    """

    talent_rows = Section(Texts, "LegendTalents")
    order_values = OptionalValue(Texts, "Spelunky", entry=ORDER)
    #: The talents are `LegendTalents` rows; `Spelunky` gives only their positions.
    columns_from = "LegendTalents"
    place = Place("Legend Talents")

    fills: LegendTalentFillRepo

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

    def _fills(self) -> None:
        """Each row's curves from the Legend Talents screen's fills, joined by its place among the keyed rows."""
        held = {int(one.index): one for one in self.fills.as_list}
        for at, one in enumerate(self.by_key.values()):
            found = held.get(at)
            if found is None:
                continue
            one.dollar_curve = found.curve
